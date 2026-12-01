from .auth import Auth
from .model import ModelFactory
from .accounts import Accounts
from .computers import Computers


class Gateway:

    URL = 'https://api.printnode.com'

    def __init__(self, **kwargs):
        url = kwargs.pop('url', self.URL)
        self._auth = Auth(url=url, **kwargs)
        self._factory = ModelFactory()
        self._accounts = Accounts(self._auth, self._factory)
        self._computers = Computers(self._auth, self._factory)

    @property
    def account(self):
        server_account = self._auth.get('whoami')
        return self._factory.create_account(server_account)

    @property
    def computers(self):
        return self._computers.get_computers

    @property
    def printers(self):
        return self._computers.get_printers

    @property
    def printjobs(self):
        return self._computers.get_printjobs

    @property
    def scales(self):
        return self._computers.get_scales

    @property
    def tag(self):
        return self._accounts.get_tag

    @property
    def api_key(self):
        return self._accounts.get_api_key

    @property
    def clientkey(self):
        return self._accounts.get_clientkey

    @property
    def clients(self):
        return self._accounts.get_clients

    @property
    def states(self):
        return self._computers.get_states

    def submit_printjob(self, *args, **kwargs):
        printjob_id = self._computers.submit_printjob(*args, **kwargs)
        printjob = self.printjobs(printjob=printjob_id)
        return printjob

    def generate_test_data(self):
        self._auth.get('test/data/generate')

    def delete_test_data(self):
        self._auth.delete('test/data/generate')

    def modify_tag(self, tagname, tagvalue):
        tag = self._accounts.modify_tag(tagname, tagvalue)
        return tag

    def delete_tag(self, tagname):
        tag = self._accounts.delete_tag(tagname)
        return tag

    def create_account(self, **kwargs):
        acc_post = self._accounts.create_account(**kwargs)
        return acc_post

    def modify_account(self, **kwargs):
        acc_id = self._accounts.modify_account(**kwargs)
        return self._factory.create_account(acc_id)

    def delete_account(self):
        boolean = self._accounts.delete_account()
        return boolean

    def delete_api_key(self, api_key):
        key = self._accounts.delete_api_key(api_key)
        return key

    def create_api_key(self, api_key):
        key = self._accounts.create_api_key(api_key)
        return key

    def modify_client_downloads(self, client_id, enabled):
        clients = self._accounts.modify_client_downloads(client_id, enabled)
        return clients
