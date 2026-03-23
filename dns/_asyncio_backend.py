"""asyncio library query support"""
import asyncio
import socket
import sys
import dns._asyncbackend
import dns._features
import dns.exception
import dns.inet
_is_win32 = sys.platform == 'win32'

def _get_running_loop():
    pass

class _DatagramProtocol:

    def __init__(self):
        self.transport = None
        self.recvfrom = None

    def connection_made(self, transport):
        pass

    def datagram_received(self, data, addr):
        pass

    def error_received(self, exc):
        pass

    def connection_lost(self, exc):
        pass

    def close(self):
        pass

async def _maybe_wait_for(awaitable, timeout):
    pass

class DatagramSocket(dns._asyncbackend.DatagramSocket):

    def __init__(self, family, transport, protocol):
        super().__init__(family)
        self.transport = transport
        self.protocol = protocol

    async def sendto(self, what, destination, timeout):
        pass

    async def recvfrom(self, size, timeout):
        pass

    async def close(self):
        pass

    async def getpeername(self):
        pass

    async def getsockname(self):
        pass

    async def getpeercert(self, timeout):
        pass

class StreamSocket(dns._asyncbackend.StreamSocket):

    def __init__(self, af, reader, writer):
        self.family = af
        self.reader = reader
        self.writer = writer

    async def sendall(self, what, timeout):
        pass

    async def recv(self, size, timeout):
        pass

    async def close(self):
        pass

    async def getpeername(self):
        pass

    async def getsockname(self):
        pass

    async def getpeercert(self, timeout):
        pass
if dns._features.have('doh'):
    import anyio
    import httpcore
    import httpcore._backends.anyio
    import httpx
    _CoreAsyncNetworkBackend = httpcore.AsyncNetworkBackend
    _CoreAnyIOStream = httpcore._backends.anyio.AnyIOStream
    from dns.query import _compute_times, _expiration_for_this_attempt, _remaining

    class _NetworkBackend(_CoreAsyncNetworkBackend):

        def __init__(self, resolver, local_port, bootstrap_address, family):
            super().__init__()
            self._local_port = local_port
            self._resolver = resolver
            self._bootstrap_address = bootstrap_address
            self._family = family
            if local_port != 0:
                raise NotImplementedError('the asyncio transport for HTTPX cannot set the local port')

        async def connect_tcp(self, host, port, timeout, local_address, socket_options=None):
            pass

        async def connect_unix_socket(self, path, timeout, socket_options=None):
            pass

        async def sleep(self, seconds):
            pass

    class _HTTPTransport(httpx.AsyncHTTPTransport):

        def __init__(self, *args, local_port=0, bootstrap_address=None, resolver=None, family=socket.AF_UNSPEC, **kwargs):
            if resolver is None:
                import dns.asyncresolver
                resolver = dns.asyncresolver.Resolver()
            super().__init__(*args, **kwargs)
            self._pool._network_backend = _NetworkBackend(resolver, local_port, bootstrap_address, family)
else:
    _HTTPTransport = dns._asyncbackend.NullTransport

class Backend(dns._asyncbackend.Backend):

    def name(self):
        pass

    async def make_socket(self, af, socktype, proto=0, source=None, destination=None, timeout=None, ssl_context=None, server_hostname=None):
        pass

    async def sleep(self, interval):
        pass

    def datagram_connection_required(self):
        pass

    def get_transport_class(self):
        pass

    async def wait_for(self, awaitable, timeout):
        pass