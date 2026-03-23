import collections
import random
import struct
from typing import Any, List
import dns.exception
import dns.ipv4
import dns.ipv6
import dns.name
import dns.rdata

class Gateway:
    """A helper class for the IPSECKEY gateway and AMTRELAY relay fields"""
    name = ''

    def __init__(self, type, gateway=None):
        self.type = dns.rdata.Rdata._as_uint8(type)
        self.gateway = gateway
        self._check()

    @classmethod
    def _invalid_type(cls, gateway_type):
        pass

    def _check(self):
        pass

    def to_text(self, origin=None, relativize=True):
        pass

    @classmethod
    def from_text(cls, gateway_type, tok, origin=None, relativize=True, relativize_to=None):
        pass

    def to_wire(self, file, compress=None, origin=None, canonicalize=False):
        pass

    @classmethod
    def from_wire_parser(cls, gateway_type, parser, origin=None):
        pass

class Bitmap:
    """A helper class for the NSEC/NSEC3/CSYNC type bitmaps"""
    type_name = ''

    def __init__(self, windows=None):
        last_window = -1
        self.windows = windows
        for window, bitmap in self.windows:
            if not isinstance(window, int):
                raise ValueError(f'bad {self.type_name} window type')
            if window <= last_window:
                raise ValueError(f'bad {self.type_name} window order')
            if window > 256:
                raise ValueError(f'bad {self.type_name} window number')
            last_window = window
            if not isinstance(bitmap, bytes):
                raise ValueError(f'bad {self.type_name} octets type')
            if len(bitmap) == 0 or len(bitmap) > 32:
                raise ValueError(f'bad {self.type_name} octets')

    def to_text(self) -> str:
        pass

    @classmethod
    def from_text(cls, tok: 'dns.tokenizer.Tokenizer') -> 'Bitmap':
        pass

    @classmethod
    def from_rdtypes(cls, rdtypes: List[dns.rdatatype.RdataType]) -> 'Bitmap':
        pass

    def to_wire(self, file: Any) -> None:
        pass

    @classmethod
    def from_wire_parser(cls, parser: 'dns.wire.Parser') -> 'Bitmap':
        pass

def _priority_table(items):
    pass

def priority_processing_order(iterable):
    pass
_no_weight = 0.1

def weighted_processing_order(iterable):
    pass

def parse_formatted_hex(formatted, num_chunks, chunk_size, separator):
    pass