import socket, struct, time

def ctrl(h, p, f, c, d):
    pk = bytes([0x55,0xaa,0,7,1,f,c,1,1,1,sum([1,f,c,1,1,1])&0xff])
    print(f"  [{d}] {pk.hex()}")
    s=socket.socket();s.settimeout(3);s.connect((h,p));s.send(pk)
    try: print(f"    rsp: {s.recv(512).hex()}")
    except: print("    rsp: timeout")
    s.close()

def query(h,p):
    q=bytes.fromhex("55aa00070150ffffffff4d")
    s=socket.socket();s.settimeout(5);s.connect((h,p));s.send(q);r=s.recv(512);s.close();return r

H,P="192.168.3.44",9999

print("=== 模拟 HA 操作: 关闭 -> 送风 ===")

# 1. 查询初始状态
r=query(H,P)
d=r[18:28];print(f"\n【初始状态】空调2: 电源={['关机','开机'][d[2]]}, 模式={d[4]}, 温度={d[3]}°C")

# 2. 关机
print("\n【步骤1】下发关闭: CTL_POWER(0x31) ctrl=0")
ctrl(H,P,0x31,0x00,"关闭")
time.sleep(1)
r=query(H,P);d=r[18:28];print(f"  状态: 电源={['关机','开机'][d[2]]}, 模式={d[4]}, 温度={d[3]}°C")

# 3. 送风 + 开机
print("\n【步骤2】下发送风: CTL_OPERATION(0x33) ctrl=4")
ctrl(H,P,0x33,0x04,"送风模式")
time.sleep(0.5)
print("【步骤3】下发开机: CTL_POWER(0x31) ctrl=1")
ctrl(H,P,0x31,0x01,"开机")

time.sleep(3)
r=query(H,P);d=r[18:28]
print(f"\n【最终状态】空调2: 电源={['关机','开机'][d[2]]}, 模式={d[4]}({'制冷'if d[4]==1 else'除湿' if d[4]==2 else'送风' if d[4]==4 else'制热'}), 温度={d[3]}°C")
print(f"\n{'✅ 成功' if d[2]==1 and d[4]==4 else '❌ 失败'}")