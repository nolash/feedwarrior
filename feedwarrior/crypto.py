import logging

import gnupg

logg = logging.getLogger(__name__)
logging.getLogger('gnupg').setLevel(logging.ERROR)
#logging.getLogger('gnupg').setLevel(logging.DEBUG)


class PGPSigner:

    def __init__(self, home_dir=None, default_key=None, passphrase=None, use_agent=False, skip_verify=False):
        self.gpg = gnupg.GPG(gnupghome=home_dir)
        self.default_key = default_key
        self.passphrase = passphrase
        self.use_agent = use_agent
        self.sign_material = None
        self.pre_buffer = []
        self.__skip_verify = skip_verify


    def sign(self, entry, passphrase=None): # msg = IssueMessage object
        if passphrase == None:
            passphrase = self.passphrase
        s = entry.serialize()
        sig = self.gpg.sign(s['payload'], keyid=self.default_key, detach=True, passphrase=passphrase)
        if sig.status != 'signature created':
            logg.error('signature failure: ' + sig.status)
            raise SignError()
        entry.set_signature(str(sig))
