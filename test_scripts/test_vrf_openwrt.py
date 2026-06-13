import socket

s = socket.socket()
s.settimeout(5)
s.connect(("192.168.3.44", 9999))
s.send(bytes.fromhex("55aa00070150ffffffff4d"))
r = s.recv(1024)
print("Response:", r.hex())
s.close()