from collections.abc import Callable
from datetime import datetime

from .library_api import TokenRejected, call_library


class MetropolLibrary():
    # library_id 8726 is the library id for the Metropol Library Mannheim
    def __init__(self, user_id: str, access_token: str,
                 refresh_token: Callable[[], str] | None = None,
                 library_id: int = 8726):
        self.library_id = library_id
        self.access_token = access_token
        self.refresh_token = refresh_token

    def get_lent_media(self):
        return self._call('GET', 'account/info')['lent']

    def get_account_info(self):
        account_info = self._call('GET', 'account/info')
        return {
            'card_valid': account_info['validUntil'],
            'fees': account_info['pendingFees']}

    def get_renewable_media(self):
        lent_media = self.get_lent_media()
        ret_val = list()
        for media in lent_media:
            if media['renewable']:
                ret_val.append(media)
        return ret_val

    def get_due_media(self, days_before_due: int = 3):
        lent_media = self.get_lent_media()
        ret_val = list()
        for media in lent_media:
            due_date = datetime.strptime(media['deadline'], '%Y-%m-%d')
            days_left = due_date - datetime.today()
            if days_left.days < days_before_due:
                ret_val.append(media)
        return ret_val

    def renew_media(self, mediums: list(), count: int = None):
        """_summary_

        Args:
            mediums (list): list of media to renew
            count (int, optional): If set, pick only the first $count items from mediums. Defaults to None.

        Returns:
            _type_: list of renewed media
        """
        renewed_media = list()
        if count:
            mediums = mediums[:count]
        for media in mediums:
            # renew media
            request_data = {'libraryId': self.library_id,
                            'recordId': media['prolongData'],
                            'steps': [{"actionId": 0}]}
            response = self._call('POST', 'prolong', json=request_data)
            new_deadline = response['details'][2]['text']
            # confirm request
            request_data['steps'].append({"actionId": 2})  # actionId 2 "ok"
            self._call('POST', 'prolong', json=request_data)
            media['deadline'] = new_deadline
            renewed_media.append(media)
            print(f"Renewed {media['title']}")
        return renewed_media

    def _call(self, method: str, path: str, **kwargs) -> dict:
        try:
            return call_library(method, path, token=self.access_token, **kwargs)
        except TokenRejected:
            if self.refresh_token is None:
                raise
            self.access_token = self.refresh_token()
            return call_library(method, path, token=self.access_token, **kwargs)
