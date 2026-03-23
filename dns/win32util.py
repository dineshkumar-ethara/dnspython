import sys
import dns._features
if sys.platform == 'win32':
    from typing import Any
    import dns.name
    _prefer_wmi = True
    import winreg
    try:
        WindowsError is None
    except KeyError:
        WindowsError = Exception
    if dns._features.have('wmi'):
        import threading
        import pythoncom
        import wmi
        _have_wmi = True
    else:
        _have_wmi = False

    def _config_domain(domain):
        pass

    class DnsInfo:

        def __init__(self):
            self.domain = None
            self.nameservers = []
            self.search = []
    if _have_wmi:

        class _WMIGetter(threading.Thread):

            def __init__(self):
                super().__init__()
                self.info = DnsInfo()

            def run(self):
                pass

            def get(self):
                pass
    else:

        class _WMIGetter:
            pass

    class _RegistryGetter:

        def __init__(self):
            self.info = DnsInfo()

        def _determine_split_char(self, entry):
            pass

        def _config_nameservers(self, nameservers):
            pass

        def _config_search(self, search):
            pass

        def _config_fromkey(self, key, always_try_domain):
            pass

        def _is_nic_enabled(self, lm, guid):
            pass

        def get(self):
            """Extract resolver configuration from the Windows registry."""
            pass
    _getter_class: Any
    if _have_wmi and _prefer_wmi:
        _getter_class = _WMIGetter
    else:
        _getter_class = _RegistryGetter

    def get_dns_info():
        """Extract resolver configuration."""
        pass