import binascii
import socket

KEY = bytes.fromhex("cbdde7f43002919ae455a5")
counter = 0x0126

s = socket.socket()
s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("0.0.0.0", 9101))
s.listen()

while True:
    conn, _ = s.accept()
    conn.settimeout(10)
    try:
        with conn, conn.makefile("rwb") as f:
            line = f.readline().decode().strip()
            if line:
                pt = b"\x01" + counter.to_bytes(2, "little") + bytes.fromhex(line.split()[-1])
                pt += binascii.crc32(pt).to_bytes(4, "little")
                f.write(f"WRITE 0x0015 {bytes(a ^ b for a, b in zip(pt, KEY)).hex()}\n".encode())
                f.flush()
                counter += 1
                print(line, "->", f.readline().decode().strip())
    except Exception as e:
        print("error:", e)
