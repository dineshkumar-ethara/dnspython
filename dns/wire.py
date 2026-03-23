import contextlib
import struct
from typing import Iterator, Optional, Tuple
import dns.exception
import dns.name

class Parser:

    def __init__(self, wire: bytes, current: int=0):
        self.wire = wire
        self.current = 0
        self.end = len(self.wire)
        if current:
            self.seek(current)
        self.furthest = current

    def remaining(self) -> int:
        pass

    def get_bytes(self, size: int) -> bytes:
        pass

    def get_counted_bytes(self, length_size: int=1) -> bytes:
        pass

    def get_remaining(self) -> bytes:
        pass

    def get_uint8(self) -> int:
        pass

    def get_uint16(self) -> int:
        pass

    def get_uint32(self) -> int:
        pass

    def get_uint48(self) -> int:
        pass

    def get_struct(self, format: str) -> Tuple:
        pass

    def get_name(self, origin: Optional['dns.name.Name']=None) -> 'dns.name.Name':
        pass

    def seek(self, where: int) -> None:
        pass

    @contextlib.contextmanager
    def restrict_to(self, size: int) -> Iterator:
        pass

    @contextlib.contextmanager
    def restore_furthest(self) -> Iterator:
        pass