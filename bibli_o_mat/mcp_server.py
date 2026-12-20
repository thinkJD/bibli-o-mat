import contextlib
import sys
from typing import TypedDict

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
from mcp.types import ToolAnnotations

from .credential_helper import CredentialHelper
from .library_api import LibraryError
from .metropol_library import MetropolLibrary
from .send_mail import SendNotification


class User(TypedDict):
    name: str
    card_number: str


class Medium(TypedDict):
    title: str
    author: str
    format: str
    deadline: str
    renewable: bool


class AccountInfo(TypedDict):
    card_valid: str
    fees: str


class RenewResult(TypedDict):
    renewed: list[Medium]
    notification_sent: bool


def build_server(
        credential_helper: CredentialHelper,
        ntfy_url: str | None) -> MCPServer:
    server = MCPServer(
        "bibli-o-mat",
        instructions="Manage loans at the Metropol library (Mannheim). "
        "Call list_users first and pass a user name to the other tools.")
    read_only = ToolAnnotations(read_only_hint=True, open_world_hint=True)

    @server.tool(title="List users", annotations=ToolAnnotations(
        read_only_hint=True, open_world_hint=False))
    def list_users() -> list[User]:
        """List the library accounts managed by bibli-o-mat."""
        return [User(name=user['name'], card_number=user['id'])
                for user in credential_helper.get_user_list()]

    @server.tool(title="List lent media", annotations=read_only)
    def list_lent(user: str) -> list[Medium]:
        """List all media a user has lent, with due date and whether each can be renewed."""
        with _library_call():
            return [_to_medium(medium) for medium in _library(
                credential_helper, user).get_lent_media()]

    @server.tool(title="List renewable media", annotations=read_only)
    def list_renewable(user: str) -> list[Medium]:
        """List the media of a user that can still be renewed."""
        with _library_call():
            return [_to_medium(medium) for medium in _library(
                credential_helper, user).get_renewable_media()]

    @server.tool(title="List due media", annotations=read_only)
    def list_due(user: str) -> list[Medium]:
        """List the media of a user that are due within three days."""
        with _library_call():
            return [_to_medium(medium) for medium in _library(
                credential_helper, user).get_due_media()]

    @server.tool(title="Get account info", annotations=read_only)
    def get_account_info(user: str) -> AccountInfo:
        """Get the card expiry date and pending fees of a user."""
        with _library_call():
            account_info = _library(credential_helper, user).get_account_info()
            return AccountInfo(
                card_valid=str(account_info['card_valid']),
                fees=str(account_info['fees']))

    @server.tool(title="Renew due media", annotations=ToolAnnotations(
        read_only_hint=False, destructive_hint=False,
        idempotent_hint=True, open_world_hint=True))
    def renew(user: str) -> RenewResult:
        """Renew all media of a user that are due within three days and send an ntfy notification if NTFY_URL is set."""
        with _library_call():
            library = _library(credential_helper, user)
            due_media = library.get_due_media()
            if not due_media:
                return RenewResult(renewed=[], notification_sent=False)
            renewed = library.renew_media(due_media)
            notification_sent = False
            if ntfy_url and renewed:
                SendNotification(ntfy_url).send_notification(
                    user, renewed, library.get_account_info())
                notification_sent = True
            return RenewResult(
                renewed=[_to_medium(medium) for medium in renewed],
                notification_sent=notification_sent)

    return server


def _library(
        credential_helper: CredentialHelper,
        user: str) -> MetropolLibrary:
    user_id = credential_helper.get_user_id_by_name(user)
    if user_id is None:
        raise ToolError(f"unknown user {user!r}, call list_users")
    credentials = credential_helper.get_credentials(user_id)
    return MetropolLibrary(
        credentials['id'], credentials['token'],
        refresh_token=lambda: credential_helper.refresh_token(user_id))


def _to_medium(medium: dict) -> Medium:
    return Medium(
        title=medium.get('title') or '',
        author=medium.get('author') or '',
        format=medium.get('format') or '',
        deadline=medium.get('deadline') or '',
        renewable=bool(medium.get('renewable')))


@contextlib.contextmanager
def _library_call():
    with contextlib.redirect_stdout(sys.stderr):
        try:
            yield
        except LibraryError as err:
            raise ToolError(str(err)) from err
