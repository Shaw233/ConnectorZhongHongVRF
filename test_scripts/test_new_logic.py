import socket
import struct
import time

def send_control(host, port, gateway, func_code, ctrl_code, outdoor_unit, indoor_unit, desc):
    """发送控制命令"""
    header = bytes([gateway, func_code, ctrl_code, 0x01])
    payload = bytes([outdoor_unit, indoor_unit])
    checksum = sum(header + payload) & 0xff
    length = len(header) + len(payload) + 1
    packet = bytes([0x55, 0xaa]) + struct.pack('>H', length) + header + payload + bytes([checksum])
    
    print(f"  [{desc}] packet: {packet.hex()}  func=0x{func_code:02x}({func_code}) ctrl=0x{ctrl_code:02x}({ctrl_code})")
    
    s = socket.socket()
    s.settimeout(3)
    s.connect((host, port))
    s.send(packet)
    try:
        resp = s.recv(1024)
        print(f"    response: {resp.hex()}")
    except:
        print(f"    response: timeout")
    finally:
        s.close()

def query_status(host, port):
    """查询全部状态"""
    query = bytes.fromhex("55aa00070150ffffffff4d")
    s = socket.socket()
    s.settimeout(5)
    s.connect((host, port))
    s.send(query)
    resp = s.recv(1024)
    s.close()
    return resp

def parse_all_units(response):
    """解析全部空调"""
    if len(response) < 8:
        return None
    count = response[7]
    units = []
    for i in range(count):
        offset = 8 + i * 10
        data = response[offset:offset+10]
        power = "开机" if data[2] == 1 else "关机"
        mode_names = {1: '制冷', 2: '除湿', 4: '送风', 8: '制热'}
        fan_names = {0: '自动', 1: '高速', 2: '中速', 4: '低速'}
        units.append({
            'indoor': data[1], 'power': power,
            'target': data[3], 'mode': data[4],
            'fan': data[5], 'room': data[6],
            'mode_name': mode_names.get(data[4], '未知'),
            'fan_name': fan_names.get(data[5], '未知'),
        })
    return units

HOST = "192.168.3.44"
PORT = 9999

print("=" * 70)
print(" 测试新控制逻辑：空调2 -> 制冷 + 23度 (不循环电源)")
print("=" * 70)

# 1. 查询当前状态
print("\n【步骤1】查询当前状态...")
resp = query_status(HOST, PORT)
units = parse_all_units(resp)
print(f"  Response: {resp.hex()}")
for u in units:
    print(f"  Unit{2}: 电源={u['power']}, 温度={u['target']}°C, 模式={u['mode_name']}({u['mode']}), 风速={u['fan_name']}({u['fan']}), 室温={u['room']}°C" if u['indoor'] == 1 else "")

# 2. 下发模式：制冷
print("\n【步骤2】下发模式: 制冷 (0x33, ctrl=1)")
send_control(HOST, PORT, 0x01, 0x33, 0x01, 0x01, 0x01, "制冷模式")
time.sleep(2)

# 3. 下发温度: 23度
print("\n【步骤3】下发温度: 23度 (0x32, ctrl=23)")
send_control(HOST, PORT, 0x01, 0x32, 23, 0x01, 0x01, "温度23度")
time.sleep(1)

# 4. 下发风速: 自动
print("\n【步骤4】下发风速: 自动 (0x34, ctrl=0)")
send_control(HOST, PORT, 0x01, 0x34, 0x00, 0x01, 0x01, "风速自动")

print("\n等待5秒让VRF处理...")
time.sleep(5)

# 5. 查询结果
print("\n【步骤5】查询最终状态...")
resp = query_status(HOST, PORT)
units = parse_all_units(resp)
print(f"  Response: {resp.hex()}")
print()
for u in units:
    status = f"{'✅' if u['target'] == 23 and u['mode'] == 1 else '❌'} "
    print(f"  空调#{u['indoor']+1}: 电源={u['power']}, 温度={u['target']}°C(目标23), 模式={u['mode_name']}({u['mode']}), 风速={u['fan_name']}({u['fan']}), 室温={u['room']}°C {status}")

print("\n" + "=" * 70)
if any(u['indoor'] == 1 and u['target'] == 23 and u['mode'] == 1 for u in units):
    print("  ✅ 成功！新控制逻辑生效：制冷23度")
else:
    print("  ❌ 未完全成功，需进一步调试")
print("=" * 70)