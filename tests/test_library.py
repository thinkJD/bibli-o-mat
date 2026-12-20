import pytest
import requests
from mcp.server.mcpserver.exceptions import ToolError

from bibli_o_mat import library_api
from bibli_o_mat.credential_helper import CredentialHelper
from bibli_o_mat.library_api import LibraryError, TokenRejected
from bibli_o_mat.mcp_server import _library_call
from bibli_o_mat.metropol_library import MetropolLibrary


class FakeResponse:
    def __init__(self, status_code: int, body=None, text: str = ''):
        self.status_code = status_code
        self.ok = status_code < 400
        self._body = body
        self.text = text

    def json(self):
        if self._body is None:
            raise requests.JSONDecodeError('Expecting value', self.text, 0)
        return self._body


@pytest.fixture
def library_answers(monkeypatch):
    answers = []
    calls = []

    def fake_request(method, url, headers, timeout, **kwargs):
        calls.append({'method': method, 'url': url,
                     'headers': headers, **kwargs})
        return answers.pop(0)

    monkeypatch.setattr(library_api.requests, 'request', fake_request)
    return answers, calls


@pytest.fixture
def credential_helper(tmp_path):
    helper = CredentialHelper(str(tmp_path / 'db.json'))
    helper.db.insert({'name': 'Fynn', 'mail': '', 'id': '123', 'password': 'secret',
                      'token': 'stale', 'last_refresh': '9999999999'})
    return helper


def test_rejected_token_is_refreshed_and_the_request_retried(library_answers, credential_helper):
    answers, calls = library_answers
    answers.extend([
        FakeResponse(401),
        FakeResponse(200, {'success': True, 'token': 'fresh'}),
        FakeResponse(200, {'lent': [{'title': 'Pettersson'}]}),
    ])
    library = MetropolLibrary('123', 'stale',
                              refresh_token=lambda: credential_helper.refresh_token('123'))

    assert library.get_lent_media() == [{'title': 'Pettersson'}]
    assert calls[2]['headers'] == {'Authorization': 'Bearer fresh'}
    assert credential_helper.get_credentials('123')['token'] == 'fresh'


def test_rejected_token_without_refresh_raises(library_answers):
    answers, _ = library_answers
    answers.append(FakeResponse(401))

    with pytest.raises(TokenRejected):
        MetropolLibrary('123', 'stale').get_lent_media()


def test_failed_login_raises_with_the_library_reason(library_answers, credential_helper):
    answers, _ = library_answers
    answers.append(FakeResponse(
        401, {'success': False, 'error': 'timeout', 'token': ''}))

    with pytest.raises(LibraryError, match='timeout'):
        credential_helper.refresh_token('123')
    assert credential_helper.get_credentials('123')['token'] == 'stale'


def test_answer_without_json_raises(library_answers):
    answers, _ = library_answers
    answers.append(FakeResponse(502, text='<html>Bad Gateway</html>'))

    with pytest.raises(LibraryError, match='HTTP 502'):
        MetropolLibrary('123', 'token').get_account_info()


def test_network_failure_raises(monkeypatch):
    def fail(*args, **kwargs):
        raise requests.ConnectionError('connection refused')

    monkeypatch.setattr(library_api.requests, 'request', fail)

    with pytest.raises(LibraryError, match='connection refused'):
        MetropolLibrary('123', 'token').get_lent_media()


def test_library_errors_reach_mcp_clients_as_tool_errors():
    with pytest.raises(ToolError, match='timeout'):
        with _library_call():
            raise LibraryError('library login for card 123 failed: timeout')
