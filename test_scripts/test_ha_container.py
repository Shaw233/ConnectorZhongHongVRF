import socket, struct, time

h = bytes([1, 0x32, 21, 1])
p = bytes([1, 1])
cksum = (sum(h+p)) & 0xff
pkt = bytes([0x55, 0xaa]) + struct.pack('>H', len(h)+len(p)+1) + h + p + bytes([cksum])
print(f'Send: {pkt.hex()}')

s = socket.socket(); s.settimeout(3)
s.connect(('192.168.3.44', 9999)); s.send(pkt); s.close()

time.sleep(2)

q = bytes.fromhex('55aa00070150ffffffff4d')
s2 = socket.socket(); s2.settimeout(5)
s2.connect(('192.168.3.44', 9999)); s2.send(q)
r = s2.recv(512); s2.close()

print(f'Resp ({len(r)}b): {r.hex()}')
# handle both 15-byte and 45-byte responses
if len(r) >= 28:
    d = r[18:28]
    print(f'AC2: power={d[2]} target={d[3]}C mode={d[4]} fan={d[5]} room={d[6]}C')
elif len(r) >= 18:
    d = r[8:18]
    print(f'ACsingle: power={d[2]} target={d[3]}C mode={d[4]} fan={d[5]} room={d[6]}C')