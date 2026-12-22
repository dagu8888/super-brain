"""Local CONNECT relay: Chromium -> 127.0.0.1:18080 -> sandbox egress proxy (auth) -> target."""
import asyncio, base64, os, sys
from urllib.parse import urlparse, unquote

UP = urlparse(os.environ["https_proxy"])
AUTH = base64.b64encode(f"{unquote(UP.username)}:{unquote(UP.password)}".encode()).decode()

async def pipe(reader, writer):
    try:
        while True:
            data = await reader.read(65536)
            if not data:
                break
            writer.write(data)
            await writer.drain()
    except Exception:
        pass
    finally:
        try:
            writer.close()
        except Exception:
            pass

async def handle(client_reader, client_writer):
    try:
        head = await asyncio.wait_for(client_reader.readuntil(b"\r\n\r\n"), timeout=15)
    except Exception:
        client_writer.close(); return
    line = head.split(b"\r\n")[0].decode("latin1")
    parts = line.split(" ")
    if len(parts) < 2 or parts[0].upper() != "CONNECT":
        client_writer.write(b"HTTP/1.1 405 Method Not Allowed\r\n\r\n")
        await client_writer.drain(); client_writer.close(); return
    target = parts[1]
    try:
        up_reader, up_writer = await asyncio.open_connection(UP.hostname, UP.port)
    except Exception as e:
        client_writer.write(b"HTTP/1.1 502 Bad Gateway\r\n\r\n")
        await client_writer.drain(); client_writer.close(); return
    req = (f"CONNECT {target} HTTP/1.1\r\nHost: {target}\r\n"
           f"Proxy-Authorization: Basic {AUTH}\r\n\r\n")
    up_writer.write(req.encode()); await up_writer.drain()
    try:
        resp_head = await asyncio.wait_for(up_reader.readuntil(b"\r\n\r\n"), timeout=15)
    except Exception:
        client_writer.close(); up_writer.close(); return
    status = resp_head.split(b"\r\n")[0]
    if b" 200 " not in status:
        client_writer.write(resp_head); await client_writer.drain()
        client_writer.close(); up_writer.close(); return
    client_writer.write(b"HTTP/1.1 200 Connection Established\r\n\r\n")
    await client_writer.drain()
    await asyncio.gather(pipe(client_reader, up_writer), pipe(up_reader, client_writer))

async def main():
    server = await asyncio.start_server(handle, "127.0.0.1", 18080)
    print("chain proxy listening 127.0.0.1:18080", flush=True)
    async with server:
        await server.serve_forever()

if __name__ == "__main__":
    asyncio.run(main())
