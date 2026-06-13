# 博联定制的中弘VRF空调接入Home Assistant

## 项目概述

本项目实现了将博联定制的中弘VRF中央空调系统集成到Home Assistant的完整方案。

**关键特性：**
- ✅ 状态查询（自动轮询）
- ✅ 电源控制（开关机）
- ✅ 温度控制（16-30度）
- ✅ 模式控制（制冷/制热/除湿/送风）
- ✅ 风速控制（自动/高速/中速/低速）

## 目录结构

```
博联定制的中弘vrf接入ha/
├─ custom_components/zhonghong/
│   ├─ climate.py          # Home Assistant Climate平台实现
│   ├─ manifest.json       # 集成定义
│   ├─ __init__.py         # 初始化
│   └─ const.py            # 常量定义
│
├─ test_scripts/           # 测试脚本归档
│   ├─ test_vrf_broadlink.py       # Broadlink协议测试
│   ├─ test_correct_structure.py   # 正确控制命令结构测试
│   ├─ test_separate_control.py    # 分开控制命令测试
│   ├─ test_parse_status.py        # 状态解析测试
│   ├─ test_vrf_openwrt.py         # OpenWrt网络测试
│   └─ climate_final.py            # 最终组件代码备份
│
├─ configuration.yaml      # Home Assistant配置示例
└─ README.md               # 本文档
```

## 安装步骤

### 1. 复制组件到Home Assistant

将 `custom_components/zhonghong/` 目录复制到Home Assistant的配置目录：

```bash
# Docker方式
docker cp custom_components/zhonghong homeassistant:/config/custom_components/

# 或直接复制到配置目录
cp -r custom_components/zhonghong /config/custom_components/
```

### 2. 配置Home Assistant

在 `configuration.yaml` 中添加：

```yaml
climate:
  - platform: zhonghong
    host: 192.168.3.44  # VRF空调系统IP
    port: 9999

logger:
  default: info
  logs:
    custom_components.zhonghong: debug  # 开启调试日志
```

### 3. 重启Home Assistant

```bash
docker restart homeassistant
```

## 核心技术要点

### 1. 正确的模式映射

根据实际抓包数据验证：

```python
HVAC_MODE_MAP = {
    1: HVACMode.COOL,      # 制冷
    2: HVACMode.DRY,       # 除湿
    4: HVACMode.FAN_ONLY,  # 送风
    8: HVACMode.HEAT,      # 制热
}
```

**注意：** PDF文档中的定义是反的！

### 2. 控制命令结构（关键）

**正确的控制包格式：**

```
Header (4字节): [gateway, func_code, ctrl_code, ac_num]
Payload (2字节): [outdoor_unit, indoor_unit]
Checksum (1字节): sum(header + payload) & 0xff
```

**操作码定义：**

- `0x31` = CTL_POWER（电源控制）
- `0x32` = CTL_TEMPERATURE（温度控制）
- `0x33` = CTL_OPERATION（模式控制）
- `0x34` = CTL_FAN_MODE（风速控制）

### 3. 控制流程

必须分步发送控制命令：

```python
# 1. 关机
send_control(0x31, 0x00)

# 2. 设置温度
send_control(0x32, 22)

# 3. 设置模式
send_control(0x33, 0x01)  # 制冷

# 4. 设置风速
send_control(0x34, 0x00)  # 自动

# 5. 开机
send_control(0x31, 0x01)
```

### 4. 协议头部

所有命令（查询和控制）都使用 `55 aa` 头部。

## 参考文档

**核心参考（必须查看）：**

1. **GitHub仓库 - 博客作者修改版**
   - https://github.com/azureology/ZhongHongHVAC (broadlink分支)
   - 关键文件：
     - `zhong_hong_hvac/protocol.py` - 协议定义、模式映射
     - `zhong_hong_hvac/hvac.py` - 控制命令实现
     - `zhong_hong_hvac/helper.py` - 校验和计算

2. **博客文章**
   - https://www.cnblogs.com/azureology/p/18979295
   - Broadlink定制协议说明
   - **注意：** 控制命令头部描述有误导性，实际应使用 `55 aa`

3. **完整总结文档**
   - `D:\5_N\mynote\ZhongHong_VRV空调集成尝试总结.md`
   - 包含完整的踩坑经验和技术细节

## 测试脚本说明

### test_vrf_broadlink.py
最初测试Broadlink协议通信的脚本，验证查询包格式。

### test_correct_structure.py
**最关键的测试！** 发现了正确的控制命令结构。

### test_separate_control.py
测试分开发送不同控制命令。

### test_parse_status.py
解析空调状态数据，验证模式映射。

### test_vrf_openwrt.py
从OpenWrt测试VRF空调网络连接。

## 踩坑经验总结

### 关键踩坑：

1. **模式映射定义反了**
   - PDF文档定义错误
   - 必须通过实际抓包数据验证

2. **控制命令结构错误**
   - ctrl_code应在Header中，不是Payload末尾
   - 这是导致控制失败的核心原因

3. **控制命令头部错误**
   - 博客描述使用 `aa 55`
   - 实际应使用 `55 aa`

4. **Payload长度错误**
   - 查询包payload应为6字节，不是5字节

5. **控制命令需要分步发送**
   - 不能一次性设置所有参数
   - 需用不同操作码分别控制

### 核心教训：

**不要盲目相信文档，必须实际测试验证所有结论！**

## 网络拓扑

```
主路由 (192.168.3.1)
  ├─ VRF空调系统 (192.168.3.44) ⭐ 直连控制
  │    └─ TCP端口 9999 (Broadlink协议)
  ├─ 博联中控屏 IC.IHG2 (192.168.3.25)
  ├─ 博联VRF网关 B18L (192.168.3.47) - 拒绝外部连接
  └─ OpenWrt旁路由 (192.168.3.233)
       └─ Home Assistant (Docker)
```

**关键发现：** VRF空调系统已直连网络，无需通过博联网关！

## 故障排查

### 无法查询状态

检查：
- VRF空调IP是否正确（192.168.3.44）
- TCP端口是否可达（9999）
- 查询包格式是否正确（`55aa00070150ffffffff4d`）

### 无法控制空调

检查：
- 控制命令结构是否正确（Header: [gateway, func_code, ctrl_code, ac_num]）
- 是否分步发送控制命令
- 控制命令头部是否使用 `55 aa`

### 模式显示错误

检查：
- 模式映射是否使用正确的定义（1=制冷，8=制热）
- 不要使用PDF文档中的定义

## 版本历史

- **2026-06-03:** 完整实现，包括控制功能
- **2026-05-31:** 初始尝试，网关连接受阻

## 许可

本项目基于开源社区贡献，感谢博客作者azureology的协议分析工作。