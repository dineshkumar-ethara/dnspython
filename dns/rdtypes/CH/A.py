import struct
import dns.immutable
import dns.rdtypes.mxbase

@dns.immutable.immutable
class A(dns.rdata.Rdata):
    """A record for Chaosnet"""
    __slots__ = ['domain', 'address']

    def __init__(self, rdclass, rdtype, domain, address):
        super().__init__(rdclass, rdtype)
        self.domain = self._as_name(domain)
        self.address = self._as_uint16(address)

    def to_text(self, origin=None, relativize=True, **kw):
        pass

    @classmethod
    def from_text(cls, rdclass, rdtype, tok, origin=None, relativize=True, relativize_to=None):
        pass

    def _to_wire(self, file, compress=None, origin=None, canonicalize=False):
        pass

    @classmethod
    def from_wire_parser(cls, rdclass, rdtype, parser, origin=None):
        pass