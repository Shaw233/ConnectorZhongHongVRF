#!/usr/bin/env python3
"""测试VRF空调Broadlink协议通信"""

import socket
import struct
import time

def test_broadlink_communication():
    """测试与VRF空调的Broadlink协议通信"""
    
    host = "192.168.3.44"
    port = 9999
    
    # 构造Broadlink查询包（来自文档）
    # 55 aa + 长度(2字节) + payload + checksum
    query = bytes.fromhex("55aa00070150ffffffff4d")
    
    print(f"测试连接: {host}:{port}")
    print(f"发送查询包: {query.hex()}")
    print()
    
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(10)
    
    try:
        # 连接
        sock.connect((host, port))
        print("[OK] TCP连接成功!")
        print()
        
        # 发送查询包
        sock.send(query)
        print("[OK] 查询包已发送")
        print()
        
        # 接收响应
        response = sock.recv(1024)
        print(f"[OK] 接收到响应: {len(response)} 字节")
        print(f"响应hex: {response.hex()}")
        print()
        
        # 解析响应
        if response[:2] == bytes([0xaa, 0x55]):
            print("[OK] Broadlink响应头部验证成功!")
            print()
            
            # 解析长度
            length = struct.unpack('>H', response[2:4])[0]
            print(f"响应长度: {length} 字节")
            
            # 提取payload
            payload = response[4:]
            
            # 解析header
            if len(payload) >= 4:
                gateway_addr = payload[0]
                operation = payload[1]
                ac_all = payload[2]
                ac_count = payload[3]
                
                print()
                print("=== 响应数据解析 ===")
                print(f"网关地址: {gateway_addr}")
                print(f"操作码: 0x{operation:02x}")
                print(f"空调范围: 0x{ac_all:02x}")
                print(f"空调数量: {ac_count}")
                print()
                
                # 解析每台空调
                if ac_count > 0 and len(payload) >= 4 + ac_count * 10:
                    print("=== 空调状态 ===")
                    for i in range(ac_count):
                        offset = 4 + i * 10
                        unit_data = payload[offset:offset+10]
                        
                        print(f"\n空调 #{i+1}:")
                        print(f"  外机地址: {unit_data[0]}")
                        print(f"  内机地址: {unit_data[1]}")
                        print(f"  电源状态: {'开机' if unit_data[2] == 1 else '关机'}")
                        print(f"  设定温度: {unit_data[3]}°C")
                        
                        mode_names = ['制冷', '制热', '除湿', '送风']
                        mode = unit_data[4]
                        mode_name = mode_names[mode] if mode < len(mode_names) else '未知'
                        print(f"  运行模式: {mode_name}")
                        
                        fan_names = ['自动', '高速', '中速', '未知', '低速']
                        fan = unit_data[5]
                        fan_name = fan_names[fan] if fan < len(fan_names) else '未知'
                        print(f"  风速: {fan_name}")
                        print(f"  室温: {unit_data[6]}°C")
                        print(f"  故障码: {unit_data[7]}")
            
            return True
        else:
            print(f"[ERROR] 无效响应头部: {response[:2].hex()}")
            return False
            
    except ConnectionRefusedError:
        print("[ERROR] 连接被拒绝")
        return False
    except socket.timeout:
        print("[ERROR] 连接超时")
        return False
    except Exception as e:
        print(f"[ERROR] 错误: {e}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        sock.close()
        print("\n连接已关闭")

if __name__ == "__main__":
    print("=" * 60)
    print("VRF空调Broadlink协议测试")
    print("目标: 192.168.3.44:9999")
    print("=" * 60)
    print()
    
    success = test_broadlink_communication()
    
    print()
    print("=" * 60)
    if success:
        print("[OK] 测试成功!")
    else:
        print("[ERROR] 测试失败")
    print("=" * 60)