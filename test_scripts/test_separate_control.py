import socket
import struct
import time

def send_control(host, port, payload, desc):
    """发送控制命令"""
    checksum = sum(payload) & 0xff
    packet = bytes([0x55, 0xaa]) + struct.pack('>H', len(payload) + 1) + payload + bytes([checksum])
    
    print(f"\n{desc}")
    print(f"Packet: {packet.hex()}")
    
    s = socket.socket()
    s.settimeout(3)
    s.connect((host, port))
    s.send(packet)
    
    try:
        resp = s.recv(1024)
        print(f"Response: {resp.hex()}")
    except:
        print("Response: timeout")
    finally:
        s.close()
    
    time.sleep(2)

print("=== 测试分开控制命令 ===")

# 空调2参数
gateway = 0x01
outdoor_unit = 0x01
indoor_unit = 0x01  # 空调2（indoor_unit_id=1）

# 1. 控制电源：开机
payload1 = bytes([
    gateway,
    0x31,  # CTL_POWER
    0x01,  # CtlStatus.ONE
    outdoor_unit,
    indoor_unit,
    0x01,  # StatusSwitch.ON
])
send_control("192.168.3.44", 9999, payload1, "1. 控制电源：开机")

# 2. 控制温度：22度
payload2 = bytes([
    gateway,
    0x32,  # CTL_TEMPERATURE
    0x01,  # CtlStatus.ONE
    outdoor_unit,
    indoor_unit,
    22,    # 温度：22度
])
send_control("192.168.3.44", 9999, payload2, "2. 控制温度：22度")

# 3. 控制模式：制冷
payload3 = bytes([
    gateway,
    0x33,  # CTL_OPERATION
    0x01,  # CtlStatus.ONE
    outdoor_unit,
    indoor_unit,
    0x01,  # StatusOperation.COOL
])
send_control("192.168.3.44", 9999, payload3, "3. 控制模式：制冷")

# 4. 控制风速：自动
payload4 = bytes([
    gateway,
    0x34,  # CTL_FAN_MODE
    0x01,  # CtlStatus.ONE
    outdoor_unit,
    indoor_unit,
    0x00,  # StatusFanMode.AUTO
])
send_control("192.168.3.44", 9999, payload4, "4. 控制风速：自动")

print("\n=== 等待5秒后查询状态 ===")
time.sleep(5)

# 查询状态
query = bytes.fromhex("55aa00070150ffffffff4d")
s5 = socket.socket()
s5.settimeout(5)
s5.connect(("192.168.3.44", 9999))
s5.send(query)
response = s5.recv(1024)
s5.close()

print(f"Response: {response.hex()}")

if len(response) >= 28:
    unit2_data = response[18:28]
    print(f"\n空调2状态: {unit2_data.hex()}")
    power = unit2_data[2]
    temp = unit2_data[3]
    mode = unit2_data[4]
    fan = unit2_data[5]
    room_temp = unit2_data[6]
    
    mode_names = {1: '制冷', 2: '除湿', 4: '送风', 8: '制热'}
    mode_name = mode_names.get(mode, '未知')
    
    print(f"电源: {'开机' if power == 1 else '关机'}")
    print(f"设定温度: {temp}°C (目标: 22°C)")
    print(f"运行模式: {mode} ({mode_name})")
    print(f"风速: {fan}")
    print(f"室温: {room_temp}°C")
    
    if power == 1 and temp == 22 and mode == 1:
        print("\n✅ 成功！空调2已开机，22度，制冷")
    else:
        print("\n❌ 未完全成功")