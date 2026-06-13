import socket
import struct
import time

def send_control_correct(host, port, gateway, func_code, ctrl_code, outdoor_unit, indoor_unit, desc):
    """发送正确的控制命令"""
    # Header: [gateway, func_code, ctrl_code, ac_num]
    header = bytes([gateway, func_code, ctrl_code, 0x01])
    
    # Payload: [outdoor_unit, indoor_unit]
    payload = bytes([outdoor_unit, indoor_unit])
    
    # 计算checksum（header + payload）
    checksum = sum(header + payload) & 0xff
    
    # 完整packet: 55 aa + length + header + payload + checksum
    length = len(header) + len(payload) + 1
    packet = bytes([0x55, 0xaa]) + struct.pack('>H', length) + header + payload + bytes([checksum])
    
    print(f"\n{desc}")
    print(f"Header: {header.hex()}")
    print(f"Payload: {payload.hex()}")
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

print("=== 测试正确的控制命令结构 ===")

gateway = 0x01
outdoor_unit = 0x01
indoor_unit = 0x01  # 空调2

# 1. 关机
send_control_correct(
    "192.168.3.44", 9999, 
    gateway,
    0x31,  # CTL_POWER
    0x00,  # OFF
    outdoor_unit, indoor_unit,
    "1. 关机"
)

time.sleep(3)

# 2. 设置温度：22度
send_control_correct(
    "192.168.3.44", 9999,
    gateway,
    0x32,  # CTL_TEMPERATURE
    22,    # 温度值
    outdoor_unit, indoor_unit,
    "2. 设置温度：22度"
)

# 3. 设置模式：制冷
send_control_correct(
    "192.168.3.44", 9999,
    gateway,
    0x33,  # CTL_OPERATION
    0x01,  # COOL
    outdoor_unit, indoor_unit,
    "3. 设置模式：制冷"
)

# 4. 设置风速：自动
send_control_correct(
    "192.168.3.44", 9999,
    gateway,
    0x34,  # CTL_FAN_MODE
    0x00,  # AUTO
    outdoor_unit, indoor_unit,
    "4. 设置风速：自动"
)

time.sleep(2)

# 5. 开机
send_control_correct(
    "192.168.3.44", 9999,
    gateway,
    0x31,  # CTL_POWER
    0x01,  # ON
    outdoor_unit, indoor_unit,
    "5. 开机"
)

print("\n=== 等待10秒后查询状态 ===")
time.sleep(10)

# 查询状态
query = bytes.fromhex("55aa00070150ffffffff4d")
s = socket.socket()
s.settimeout(5)
s.connect(("192.168.3.44", 9999))
s.send(query)
response = s.recv(1024)
s.close()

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
        print("\n✅ 完全成功！空调2已开机，22度，制冷")
    elif power == 1 and mode == 1:
        print(f"\n⚠️  部分成功：已开机制冷，但温度={temp}度（不是22度）")
    else:
        print("\n❌ 未成功")