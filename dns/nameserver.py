from typing import Optional, Union
from urllib.parse import urlparse
import dns.asyncbackend
import dns.asyncquery
import dns.inet
import dns.message
import dns.query

class Nameserver:

    def __init__(self):
        pass

    def __str__(self):
        raise NotImplementedError

    def kind(self) -> str:
        pass

    def is_always_max_size(self) -> bool:
        pass

    def answer_nameserver(self) -> str:
        pass

    def answer_port(self) -> int:
        pass

    def query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

    async def async_query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool, backend: dns.asyncbackend.Backend, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

class AddressAndPortNameserver(Nameserver):

    def __init__(self, address: str, port: int):
        super().__init__()
        self.address = address
        self.port = port

    def kind(self) -> str:
        pass

    def is_always_max_size(self) -> bool:
        pass

    def __str__(self):
        ns_kind = self.kind()
        return f'{ns_kind}:{self.address}@{self.port}'

    def answer_nameserver(self) -> str:
        pass

    def answer_port(self) -> int:
        pass

class Do53Nameserver(AddressAndPortNameserver):

    def __init__(self, address: str, port: int=53):
        super().__init__(address, port)

    def kind(self):
        pass

    def query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

    async def async_query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool, backend: dns.asyncbackend.Backend, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

class DoHNameserver(Nameserver):

    def __init__(self, url: str, bootstrap_address: Optional[str]=None, verify: Union[bool, str]=True, want_get: bool=False):
        super().__init__()
        self.url = url
        self.bootstrap_address = bootstrap_address
        self.verify = verify
        self.want_get = want_get

    def kind(self):
        pass

    def is_always_max_size(self) -> bool:
        pass

    def __str__(self):
        return self.url

    def answer_nameserver(self) -> str:
        pass

    def answer_port(self) -> int:
        pass

    def query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool=False, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

    async def async_query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool, backend: dns.asyncbackend.Backend, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

class DoTNameserver(AddressAndPortNameserver):

    def __init__(self, address: str, port: int=853, hostname: Optional[str]=None, verify: Union[bool, str]=True):
        super().__init__(address, port)
        self.hostname = hostname
        self.verify = verify

    def kind(self):
        pass

    def query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool=False, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

    async def async_query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool, backend: dns.asyncbackend.Backend, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

class DoQNameserver(AddressAndPortNameserver):

    def __init__(self, address: str, port: int=853, verify: Union[bool, str]=True, server_hostname: Optional[str]=None):
        super().__init__(address, port)
        self.verify = verify
        self.server_hostname = server_hostname

    def kind(self):
        pass

    def query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool=False, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass

    async def async_query(self, request: dns.message.QueryMessage, timeout: float, source: Optional[str], source_port: int, max_size: bool, backend: dns.asyncbackend.Backend, one_rr_per_rrset: bool=False, ignore_trailing: bool=False) -> dns.message.Message:
        pass