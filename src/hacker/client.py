import asyncio
import json
from asyncio import StreamReader, StreamWriter


class AuthClient:

    def __init__(self, host: str, port: int):
        self.host = host
        self.port = port
        self.reader: StreamReader | None = None
        self.writer: StreamWriter | None = None

    async def connect(self):
        self.reader, self.writer = await asyncio.open_connection(self.host, self.port)

    async def send(self, payload: dict) -> dict:
        assert self.writer is not None and self.reader is not None

        self.writer.write(json.dumps(payload).encode())
        await self.writer.drain()

        data = await self.reader.read(1024)
        return json.loads(data.decode())

    async def close(self):
        assert self.writer is not None and self.reader is not None

        self.writer.close()
        await self.writer.wait_closed()
