import socket

query = bytes.fromhex("55aa00070150ffffffff4d")
s = socket.socket()
s.settimeout(5)
s.connect(("192.168.3.44", 9999))
s.send(query)
response = s.recv(1024)
print(f"Response: {response.hex()}")
s.close()

print("\n=== 正确解析 ===")
print(f"Header: {response[0:2].hex()}")
print(f"Length: {response[2:4].hex()}")
print(f"Gateway: {response[4]}")
print(f"Operation: {response[5]}")
print(f"AC range: {response[6]}")
print(f"AC count: {response[7]}")

for i in range(4):
    offset = 8 + i * 10
    unit_data = response[offset:offset+10]
    print(f"\n空调{i+1} (offset {offset}): {unit_data.hex()}")
    power = unit_data[2]
    temp = unit_data[3]
    mode = unit_data[4]
    fan = unit_data[5]
    room_temp = unit_data[6]
    print(f"  电源: {'开机' if power == 1 else '关机'}")
    print(f"  设定温度: {temp}°C")
    print(f"  运行模式: {mode}")
    print(f"  风速: {fan}")
    print(f"  室温: {room_temp}°C")