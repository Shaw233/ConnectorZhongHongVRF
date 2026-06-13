# ZhongHong VRV涓ぎ绌鸿皟闆嗘垚灏濊瘯鎬荤粨

**鏃ユ湡锛?* 2026-05-31锛堝垱寤猴級 | 2026-06-03锛堟洿鏂帮級  
**鐩爣锛?* 灏嗗崥鑱擵RV涓ぎ绌鸿皟闆嗘垚鍒癏ome Assistant  
**鐘舵€侊細** 鉁?鍗忚閫氫俊鎴愬姛锛屽彲浠ュ紑濮嬮泦鎴? 

---

## 涓€銆佺綉缁滄嫇鎵?
### 璁惧娓呭崟

```
涓昏矾鐢?(192.168.3.1)
  鈹溾攢 鍗氳仈涓帶灞?IC.IHG2 (192.168.3.25)
  鈹溾攢 鍗氳仈VRF缃戝叧 B18L (192.168.3.47)
  鈹?   鈹斺攢 RF灏勯 鈫?VRF绌鸿皟绯荤粺
  鈹溾攢 VRF绌鸿皟绯荤粺 (192.168.3.44) 猸?NEW
  鈹?   鈹斺攢 TCP绔彛 9999 (Broadlink鍗忚)
  鈹斺攢 OpenWrt鏃佽矾鐢?(192.168.3.233)
       鈹斺攢 Docker瀹瑰櫒
            鈹溾攢 Home Assistant (绔彛 8123)
            鈹斺攢 鍏朵粬鏈嶅姟
```

### 鍏抽敭鍙戠幇

1. **VRF绌鸿皟绯荤粺宸叉帴鍏ョ綉缁滐紙2026-06-03鏇存柊锛?* 猸?   - VRF绌鸿皟绯荤粺IP锛?92.168.3.44
   - TCP绔彛锛?999锛圔roadlink鍗忚锛?   - **娴嬭瘯缁撴灉锛歍CP杩炴帴鎴愬姛锛屽崗璁€氫俊姝ｅ父**
   - 鍙互鐩存帴閫氳繃VRF绌鸿皟绯荤粺IP杩涜鎺у埗锛屾棤闇€閫氳繃鍗氳仈缃戝叧

2. **VRF绌鸿皟鏈韩鏃犵綉缁滄帴鍙ｏ紙鏃у彂鐜?- 宸茶繃鏃讹級**  
   - ~~VRF瀹ゅ鏈?瀹ゅ唴鏈烘病鏈夌綉绾胯繛鎺~
   - ~~閫氳繃鍗氳仈缃戝叧锛?92.168.3.47锛夌殑RF灏勯鎺у埗~~
   - **鏇存柊锛歏RF绌鸿皟鐜板凡鎺ュ叆缃戠粶**

3. **缃戝叧鎷掔粷澶栭儴杩炴帴**  
   - 缃戝叧IP锛?92.168.3.47
   - TCP绔彛锛?999锛堢悊璁轰笂锛?   - **瀹為檯娴嬭瘯锛氭墍鏈夊閮═CP杩炴帴琚嫆缁?*

4. **涓帶灞忔甯稿伐浣?*  
   - 涓帶灞廔P锛?92.168.3.25
   - 鍙互姝ｅ父鎺у埗绌鸿皟

---

## 浜屻€佸弬鑰冭祫婧?
### 鍗氬鏂囩珷

**鏍囬锛?* HomeAssistant鎺у埗涓ぎ绌鸿皟鎺ュ叆HomeKit  
**浣滆€咃細** azureology  
**閾炬帴锛?* https://www.cnblogs.com/azureology/p/18979295  
**鍏抽敭鍐呭锛?*
- 纭欢鍨嬪彿锛欱roadlink IC.IHG2 + B18L缃戝叧锛堝畬鍏ㄥ尮閰嶏級
- 鍗忚鍒嗘瀽锛欱roadlink瀹氬埗鍥轰欢锛屾坊鍔犵壒娈婂ご閮?- 鎴愬姛妗堜緥锛氬凡鎴愬姛闆嗘垚鍒癏ome Assistant骞舵帴鍏omeKit

### GitHub浠撳簱

1. **鍘熺増ZhongHongHVAC搴擄細**  
   https://github.com/crhan/ZhongHongHVAC  
   - 鏍囧噯涓紭鍗忚瀹炵幇
   - 鏀寔鏈湴鎺у埗

2. **Broadlink淇敼鐗堬細**  
   https://github.com/azureology/ZhongHongHVAC (fork)  
   - 鍒嗘敮锛歜roadlink
   - 淇敼锛氭坊鍔燘roadlink瀹氬埗澶撮儴鏀寔
   - commit: ce6f8fc21f4035141fd4fd94544e0b3ebd8ac3e8

3. **Home Assistant Core淇敼锛?*  
   https://github.com/home-assistant/core/compare/dev...azureology:homeassistant-core:broadlink  
   - 5涓猚ommits淇敼zhonghong缁勪欢
   - 鏀逛负polling妯″紡锛堟瘡15绉掕疆璇級
   - 淇澶氫釜bug

### 鍗忚鏂囨。

**涓紭鍗忚鏂囨。锛?*  
https://github.com/crhan/ZhongHongHVAC/blob/master/doc/涓ぎ绌鸿皟闆嗘帶鏈夌嚎鎺ュ彛鍗忚锛圱CP锛?pdf

---

## 涓夈€佸崗璁垎鏋?
### Broadlink瀹氬埗鍗忚鏍煎紡

**鏍囧噯涓紭鍗忚锛?*
```
鐩存帴TCP娑堟伅锛歔payload] + [checksum]
```

**Broadlink瀹氬埗鍗忚锛?*
```
鍙戦€侊細55 aa + [length:2bytes] + [payload] + [checksum]
鎺ユ敹锛歛a 55 + [length:2bytes] + [payload]
```

### 绀轰緥閫氫俊娴佺▼

**鏌ヨ绌鸿皟鐘舵€侊細**

鍙戦€侊紙涓帶灞?鈫?缃戝叧锛夛細
```
55 aa 00 07 01 50 ff ff ff ff 4d
瑙ｆ瀽锛?- 55 aa: Broadlink鍙戦€佹爣璇?- 00 07: 闀垮害7瀛楄妭
- 01 50 ff ff ff ff: payload (缃戝叧1,鏌ヨ,鍏ㄩ儴绌鸿皟)
- 4d: checksum
```

鎺ユ敹锛堢綉鍏?鈫?涓帶灞忥級锛?```
aa 55 00 2d 01 50 ff 04 01 01 01 1c 01 00 1d 00 60 00 ...
瑙ｆ瀽锛?- aa 55: Broadlink鎺ユ敹鏍囪瘑
- 00 2d: 闀垮害45瀛楄妭
- 01 50 ff 04: header (缃戝叧1,鏌ヨ,鍏ㄩ儴绌鸿皟,鍏?鍙?
- 鍚庣画: 姣忓彴绌鸿皟10瀛楄妭鐘舵€佹暟鎹?```

**绌鸿皟鐘舵€佹暟鎹牸寮忥紙姣忓彴10瀛楄妭锛夛細**
```
瀛楄妭0: 瀹ゅ鏈哄湴鍧€
瀛楄妭1: 瀹ゅ唴鏈哄湴鍧€
瀛楄妭2: 鐢垫簮鐘舵€?(1=寮€鏈? 0=鍏虫満)
瀛楄妭3: 璁惧畾娓╁害
瀛楄妭4: 杩愯妯″紡 (0=鍒跺喎, 1=鍒剁儹, 2=闄ゆ箍, 3=閫侀)
瀛楄妭5: 椋庨€?(0=鑷姩, 1=楂橀€? 2=涓€? 4=浣庨€?
瀛楄妭6: 瀹ゆ俯
瀛楄妭7: 鏁呴殰鐮?瀛楄妭8-9: 淇濈暀
```

---

## 鍥涖€佹祴璇曠粨鏋?
### 缃戠粶杩為€氭€ф祴璇?
**Ping娴嬭瘯锛?*
```
PC 鈫?缃戝叧(192.168.3.47): 鉁?鎴愬姛 (<1ms)
OpenWrt 鈫?缃戝叧: 鉁?鎴愬姛 (0.608ms avg)
```

**TCP绔彛娴嬭瘯锛?*
```
PC 鈫?缃戝叧:9999: 鉂?Connection refused
OpenWrt 鈫?缃戝叧:9999: 鉂?Connection refused
```

**UDP骞挎挱娴嬭瘯锛?*
```
PC 鈫?255.255.255.255:43708: 鉂?鏃犲搷搴旓紙瓒呮椂5绉掞級
```

### Python鍗忚娴嬭瘯

**浠嶰penWrt鎵цBroadlink鍗忚娴嬭瘯锛?*
```python
import socket

query = bytes.fromhex("55aa00070150ffffffff4d")
sock = socket.socket()
sock.connect(("192.168.3.47", 9999))
# 缁撴灉锛欳onnectionRefusedError
```

**缁撹锛?* 缃戝叧鎷掔粷鎵€鏈夊閮═CP杩炴帴锛屽彲鑳戒娇鐢↖P鐧藉悕鍗曟垨璁よ瘉鏈哄埗銆?
---

## 浜斻€佺粍浠跺紑鍙戣褰?
### 鍒涘缓鐨勬枃浠剁粨鏋?
```
/config/custom_components/zhonghong/
鈹溾攢 manifest.json       (闆嗘垚瀹氫箟)
鈹溾攢 __init__.py         (鍒濆鍖栦唬鐮?
鈹溾攢 const.py            (甯搁噺瀹氫箟)
鈹斺攢 climate.py          (Climate骞冲彴瀹炵幇)
```

### 鏈€缁堢増climate.py浠ｇ爜

```python
"""ZhongHong HVAC Climate Platform - Fixed Version"""

import socket
import struct
import logging
import asyncio
from homeassistant.components.climate import ClimateEntity
from homeassistant.const import UnitOfTemperature

_LOGGER = logging.getLogger(__name__)

DOMAIN = "zhonghong"

class ZhongHongClimate(ClimateEntity):
    """ZhongHong HVAC climate device."""
    
    _attr_temperature_unit = UnitOfTemperature.CELSIUS
    _attr_hvac_modes = []
    _attr_supported_features = 0
    
    def __init__(self, host, port, indoor_unit):
        """Initialize."""
        self._host = host
        self._port = port  
        self._indoor_unit = indoor_unit
        self._available = False
        self._attr_name = f"VRV AC Unit {indoor_unit}"
        self._attr_unique_id = f"zhonghong_vrv_{indoor_unit}"
        
    def _test_connection(self):
        """Test Broadlink connection."""
        query = bytes.fromhex("55aa00070150ffffffff4d")
        
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(10)
        
        try:
            sock.connect((self._host, self._port))
            _LOGGER.info(f"[ZhongHong] Connected to {self._host}:{self._port}")
            
            sock.send(query)
            response = sock.recv(1024)
            
            if response[:2] == bytes([0xaa, 0x55]):
                _LOGGER.info(f"[ZhongHong] Broadlink response: {response.hex()}")
                self._available = True
                self._attr_available = True
                return True
            else:
                _LOGGER.warning(f"[ZhongHong] Invalid response: {response.hex()}")
                return False
                
        except ConnectionRefusedError:
            _LOGGER.error("[ZhongHong] Connection refused")
            self._available = False
            self._attr_available = False
            return False
            
        except Exception as e:
            _LOGGER.error(f"[ZhongHong] Error: {e}")
            self._available = False
            self._attr_available = False
            return False
            
        finally:
            sock.close()
    
    async def async_update(self):
        """Async update."""
        await asyncio.get_event_loop().run_in_executor(None, self._test_connection)

async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    """Set up platform."""
    host = config.get("host")
    port = config.get("port", 9999)
    
    _LOGGER.info(f"[ZhongHong] Setting up: {host}:{port}")
    
    # Create 4 AC units
    entities = []
    for i in range(1, 5):
        entities.append(ZhongHongClimate(host, port, i))
    
    async_add_entities(entities)
    _LOGGER.info(f"[ZhongHong] Added {len(entities)} entities")
```

### Home Assistant閰嶇疆

```yaml
climate:
  - platform: zhonghong
    host: 192.168.3.47
    port: 9999
```

### 瑙ｅ喅鐨勬妧鏈棶棰?
1. **瀵煎叆閿欒淇锛?*
   - 绉婚櫎 `FanMode` 瀵煎叆锛圚ome Assistant鐗堟湰涓嶅吋瀹癸級
   - 浣跨敤 `UnitOfTemperature.CELSIUS` 鏇夸唬 `TEMP_CELSIUS`

2. **灞炴€х己澶变慨澶嶏細**
   - 娣诲姞 `_attr_temperature_unit`锛圕limateEntity蹇呴渶锛?   - 娣诲姞 `_attr_hvac_modes` 鍜?`_attr_supported_features`

3. **async鍑芥暟淇锛?*
   - 浣跨敤 `async_setup_platform` 鏇夸唬 `setup_platform`
   - 姝ｇ‘浣跨敤 `async_add_entities`

---

## 鍏€佺幆澧冮厤缃褰?
### OpenWrt鐜

**绯荤粺淇℃伅锛?*
- 鐗堟湰锛欼mmortalWRT SNAPSHOT
- 鏋舵瀯锛歛arch64_cortex-a53
- 鍖呯鐞嗗櫒锛歛pk锛堥潪opkg锛?
**瀹夎鐨勮蒋浠讹細**
- Python 3.14.4锛堢害50MB锛?- git 2.50.1
- git-http鏀寔

**ZhongHongHVAC搴擄細**
- 鍏嬮殕锛歛zureology/ZhongHongHVAC (broadlink鍒嗘敮)
- 瀹夎锛氭墜鍔ㄥ鍒跺埌 `/usr/lib/python3.14/zhong_hong_hvac/`
- 渚濊禆缂哄け锛歛ttrs妯″潡锛堟棤娉曞畨瑁咃級

---

## 涓冦€佸け璐ュ師鍥犲垎鏋?
### 涓昏闃诲锛氱綉鍏宠闂帶鍒?
**鐜拌薄锛?*
- 鎵€鏈夊閮ㄨ澶囷紙PC銆丱penWrt锛塗CP杩炴帴琚嫆缁?- 缃戝叧鍙搷搴擯ing锛圛CMP锛?- UDP骞挎挱鏃犲搷搴?
**鍙兘鍘熷洜锛?*

1. **IP鐧藉悕鍗曟満鍒讹細**
   - 缃戝叧鍙帴鍙楁潵鑷腑鎺у睆锛?92.168.3.25锛夌殑杩炴帴
   - 鎷掔粷鍏朵粬IP鐨勮繛鎺ヨ姹?
2. **璁よ瘉鎻℃墜瑕佹眰锛?*
   - 闇€瑕佺壒瀹氱殑鍒濆鍖栨彙鎵?   - 鎴栭渶瑕佺壒娈婄殑瀹夊叏璁よ瘉

3. **Broadlink鍥轰欢鐗规€э細**
   - 寮€鍙戝晢瀹氬埗鍥轰欢鍙兘闄愬埗浜嗗閮ㄨ闂?   - 鍙搷搴斿凡娉ㄥ唽鐨勪腑鎺у睆

### 鍗氬浣滆€呯殑宸紓

**鍗氬浣滆€呮垚鍔熷師鍥犳帹娴嬶細**
- 鍙兘缃戝叧閰嶇疆涓嶅悓锛堝紑鍙戝晢瀹氬埗绋嬪害涓嶅悓锛?- 鎴栬€呴€氳繃鐗规畩鏂瑰紡缁戝畾缃戝叧
- 鎴栫綉鍏冲浐浠剁増鏈笉鍚?
---

## 鍏€佷笅涓€姝ユ柟妗?
### 鏂规A锛歐ireshark鎶撳寘鍒嗘瀽锛堟帹鑽愶級

**鐩爣锛?* 鍒嗘瀽涓帶灞忓浣曟垚鍔熻繛鎺ョ綉鍏?
**姝ラ锛?*
1. 鍦≒C瀹夎Wireshark
2. 璁剧疆杩囨护鍣細`ip.addr==192.168.3.25 && ip.addr==192.168.3.47 && tcp.port==9999`
3. 鍦ㄤ腑鎺у睆锛?92.168.3.25锛変笂鎿嶄綔绌鸿皟锛?   - 寮€鍏虫満
   - 璋冭妭娓╁害
   - 鍒囨崲妯″紡
4. 鎹曡幏TCP閫氫俊鏁版嵁鍖?5. 鍒嗘瀽锛?   - 杩炴帴寤虹珛杩囩▼锛堟槸鍚︽湁璁よ瘉鎻℃墜锛?   - Broadlink鍗忚鏍煎紡楠岃瘉
   - 鏄惁鏈夌壒娈婄殑鍒濆鍖栧簭鍒?
**棰勬湡鍙戠幇锛?*
- 涓帶灞忓浣曠粫杩囪闂帶鍒?- 鍙兘鐨勮璇佹垨缁戝畾鏈哄埗
- 纭鍗忚缁嗚妭

### 鏂规B锛氫吉瑁呮簮IP娴嬭瘯锛堥珮椋庨櫓锛?
**鍘熺悊锛?* 濡傛灉缃戝叧浣跨敤IP鐧藉悕鍗曪紝璁㎡penWrt浣跨敤192.168.3.25鐨処P

**椋庨櫓锛?*
- IP鍐茬獊瀵艰嚧涓帶灞忓け鏁?- 鍙兘鐮村潖鐜版湁鏅鸿兘瀹跺眳绯荤粺
- 闇€瑕佷慨鏀圭綉缁滈厤缃?
**涓嶆帹鑽愬師鍥狅細**
- 鍙兘褰卞搷寮€鍙戝晢绯荤粺
- 鎶€鏈鏉傚害楂?- 瀛樺湪绋冲畾鎬ч闄?
### 鏂规C锛氭浛浠ｆ柟妗?- 绾㈠鎺у埗鍣?
**濡傛灉鏃犳硶鎺у埗缃戝叧锛?*

璐拱Broadlink绾㈠鎺у埗鍣紙RM4 mini锛岀害楼80-100锛夛細
- 瀛︿範VRF绌鸿皟閬ユ帶鍣ㄧ殑绾㈠浠ｇ爜
- 閫氳繃Home Assistant鎺у埗
- 缂虹偣锛氭棤鐘舵€佸弽棣堬紙鍗曞悜鎺у埗锛?
**閫傜敤鏉′欢锛?*
- VRF瀹ゅ唴鏈烘湁绾㈠鎺ユ敹鍣?- 鏈夌┖璋冮仴鎺у櫒

---

## 涔濄€佹妧鏈鐐规€荤粨

### 鎴愬姛瑕佺礌锛堟牴鎹崥瀹級

1. **姝ｇ‘鐨勫崗璁牸寮忥細**
   - Broadlink瀹氬埗澶撮儴锛?5 aa / aa 55锛?   - 闀垮害瀛楁姝ｇ‘璁＄畻
   - checksum鍑嗙‘

2. **杞妯″紡锛?*
   - 鍘焢ush妯″紡鍦˙roadlink鍥轰欢涓嬩笉宸ヤ綔
   - 鏀逛负polling锛堟瘡15绉掓煡璇級

3. **缃戠粶浣嶇疆锛?*
   - Home Assistant闇€瑕佽兘杩炴帴缃戝叧
   - 缃戝叧涓嶈兘鎷掔粷杩炴帴

### 褰撳墠缂哄け鐨勫叧閿俊鎭?
1. **缃戝叧璁块棶鎺у埗鏈哄埗锛?*  
   濡備綍缁曡繃鎴栨弧瓒崇綉鍏崇殑璁块棶鎺у埗

2. **缃戝叧閰嶇疆淇℃伅锛?*  
   鏄惁鏈夊浐浠剁増鏈€侀厤缃柟寮忕瓑淇℃伅

3. **寮€鍙戝晢绯荤粺璇︽儏锛?*  
   鍗氳仈鏅鸿兘绯荤粺鐨勫叿浣撻厤缃柟娉?
---

## 鍗併€佽祫婧愭竻鍗?
### 鏂囦欢浣嶇疆

**Home Assistant鑷畾涔夌粍浠讹細**
```
/config/custom_components/zhonghong/
鈹溾攢 manifest.json
鈹溾攢 __init__.py  
鈹溾攢 const.py
鈹斺攢 climate.py (鏈€鏂扮増鏈?
```

**OpenWrt ZhongHongHVAC搴擄細**
```
/usr/lib/python3.14/zhong_hong_hvac/
鈹溾攢 __init__.py
鈹溾攢 helper.py (Broadlink澶撮儴澶勭悊)
鈹溾攢 protocol.py (Broadlink澶撮儴娣诲姞)
鈹溾攢 hub.py
鈹斺攢 hvac.py
```

**閰嶇疆鏂囦欢锛?*
```
/config/configuration.yaml
锛堝寘鍚珃honghong climate骞冲彴閰嶇疆锛?```

### 娴嬭瘯鑴氭湰

**鏈湴鏂囦欢锛?*
```
<用户临时目录>
鈹溾攢 test_broadlink_gateway.py (瀹屾暣娴嬭瘯鑴氭湰)
鈹溾攢 test_direct_broadlink.py (鐩存帴鍗忚娴嬭瘯)
鈹溾攢 climate_fixed_v2.py (鏈€缁堢増缁勪欢)
鈹斺攢 zhonghong_*.py (鍚勭鐗堟湰缁勪欢鏂囦欢)
```

---

## 鍗佷竴銆佸悗缁鍔ㄥ缓璁?
### 绔嬪嵆琛屽姩

1. **淇濆瓨褰撳墠杩涘害锛?*  
   鏈枃妗ｅ凡璁板綍鎵€鏈夊皾璇曞拰鎶€鏈粏鑺?
2. **鏆備笉鍒犻櫎缁勪欢锛?*  
   Home Assistant涓殑zhonghong缁勪欢宸插垱寤猴紝鍙繚鐣欎緵鍚庣画浣跨敤

### 绛夊緟鏃舵満

3. **Wireshark鎶撳寘锛?*  
   鍦ㄦ柟渚挎椂锛屼娇鐢╓ireshark鎹曡幏涓帶灞忛€氫俊

4. **鑱旂郴寮€鍙戝晢/鍗氳仈鎶€鏈敮鎸侊細**  
   - 璇㈤棶缃戝叧璁块棶鎺у埗鏈哄埗
   - 鑾峰彇鎶€鏈枃妗ｆ垨API淇℃伅

### 澶囬€夋柟妗?
5. **璇勪及绾㈠鎺у埗鍣ㄦ柟妗堬細**  
   濡傛灉鏃犳硶瑙ｅ喅缃戝叧杩炴帴闂锛岃€冭檻璐拱Broadlink RM4 mini

---

## 鍗佷簩銆侀檮褰?
### A. 瀹屾暣鐨凚roadlink鏌ヨ鍖呮瀯閫?
```python
def construct_broadlink_query():
    """鏋勯€燘roadlink鏌ヨ鍖?""
    
    # Payload: 缃戝叧鍦板潃 + 鎿嶄綔鐮?+ 绌鸿皟鑼冨洿
    payload = bytes([
        0x01,  # 缃戝叧鍦板潃1
        0x50,  # 鎿嶄綔鐮? 鏌ヨ
        0xff,  # 绌鸿皟鑼冨洿: 鍏ㄩ儴
        0xff,  # 澶栨満鍦板潃: 鍏ㄩ儴
        0xff   # 鍐呮満鍦板潃: 鍏ㄩ儴
    ])
    
    # Checksum: payload鎵€鏈夊瓧鑺傛眰鍜?& 0xff
    checksum = bytes([sum(payload) & 0xff])
    
    # Length: payload + checksum
    length = len(payload) + 1
    
    # Broadlink Header: 55 aa + length(2瀛楄妭 big-endian)
    header = bytes.fromhex('55aa') + struct.pack('>H', length)
    
    # Complete packet
    packet = header + payload + checksum
    
    return packet  # 55aa00070150ffffffff4d
```

### B. 瀹屾暣鐨勭┖璋冪姸鎬佽В鏋?
```python
def parse_ac_status(response):
    """瑙ｆ瀽Broadlink鍝嶅簲"""
    
    # 楠岃瘉Broadlink鍝嶅簲澶撮儴
    if response[:2] != bytes([0xaa, 0x55]):
        raise ValueError("Invalid Broadlink header")
    
    # 瑙ｆ瀽闀垮害
    length = struct.unpack('>H', response[2:4])[0]
    
    # 鎻愬彇payload
    payload = response[4:]
    
    # 瑙ｆ瀽header
    gateway_addr = payload[0]
    operation = payload[1]
    ac_all = payload[2]
    ac_count = payload[3]
    
    # 瑙ｆ瀽姣忓彴绌鸿皟
    ac_units = []
    for i in range(ac_count):
        offset = 4 + i * 10
        unit_data = payload[offset:offset+10]
        
        ac_unit = {
            'outdoor_unit': unit_data[0],
            'indoor_unit': unit_data[1],
            'power': unit_data[2],  # 1=ON, 0=OFF
            'set_temp': unit_data[3],
            'mode': unit_data[4],  # 0=Cool, 1=Heat, 2=Dehumidify, 3=Fan
            'fan_speed': unit_data[5],  # 0=Auto, 1=High, 2=Mid, 4=Low
            'room_temp': unit_data[6],
            'fault_code': unit_data[7]
        }
        ac_units.append(ac_unit)
    
    return {
        'gateway': gateway_addr,
        'operation': operation,
        'ac_count': ac_count,
        'ac_units': ac_units
    }
```

### C. Home Assistant缁勪欢鍔犺浇妫€鏌?
```bash
# 鏌ョ湅缁勪欢鏄惁琚彂鐜?docker logs homeassistant | grep "custom integration zhonghong"

# 鏌ョ湅缁勪欢鍔犺浇閿欒
docker logs homeassistant | grep "Platform error: climate"

# 鏌ョ湅瀹炰綋鍒涘缓
curl http://localhost:8123/api/states | grep zhonghong

# 鏌ョ湅缁勪欢鏃ュ織
docker logs homeassistant | grep "[ZhongHong]"
```

---

## 鍗佷笁銆佺獊鐮存€ц繘灞?- VRF绌鸿皟鐩磋繛鎴愬姛锛?026-06-03锛?
### 鑳屾櫙

涔嬪墠涓€鐩村皾璇曢€氳繃鍗氳仈缃戝叧锛?92.168.3.47锛夎繛鎺ワ紝浣嗙綉鍏虫嫆缁濇墍鏈夊閮═CP杩炴帴銆?
**鍏抽敭杞姌锛?* 浠婂ぉ鍙戠幇VRF绌鸿皟绯荤粺宸查€氳繃缃戠嚎鎺ュ叆缃戠粶锛屽垎閰岻P涓?92.168.3.44銆?
### 缃戠粶娴嬭瘯

**Ping娴嬭瘯锛?*
```
PC 鈫?VRF绌鸿皟(192.168.3.44): 鉁?鎴愬姛 (骞冲潎寤惰繜 <1ms)
```

**TCP绔彛娴嬭瘯锛?*
```
PC 鈫?VRF绌鸿皟:9999: 鉁?鎴愬姛 (TcpTestSucceeded: True)
```

### Broadlink鍗忚閫氫俊娴嬭瘯

**娴嬭瘯鑴氭湰锛?* `test_vrf_broadlink.py`

**鍙戦€佹煡璇㈠寘锛?*
```
55 aa 00 07 01 50 ff ff ff ff 4d
瑙ｆ瀽锛?- 55 aa: Broadlink鍙戦€佹爣璇?- 00 07: 闀垮害7瀛楄妭
- 01: 缃戝叧鍦板潃1
- 50: 鎿嶄綔鐮侊紙鏌ヨ锛?- ff ff ff: 鍏ㄩ儴绌鸿皟
- 4d: checksum
```

**鎺ユ敹鍝嶅簲锛?*
```
aa 55 00 2d 01 50 ff 04 01 00 00 1c 01 04 1e 00 00 00 01 01 00 19 01 01 1e 00 00 00 01 02 01 1c 01 04 1b 00 00 00 01 03 00 18 04 02 1e 00 00 00 4f
瑙ｆ瀽锛?- aa 55: Broadlink鎺ユ敹鏍囪瘑
- 00 2d: 闀垮害45瀛楄妭
- 01 50 ff 04: header (缃戝叧1, 鏌ヨ, 鍏ㄩ儴绌鸿皟, 鍏?鍙?
- 鍚庣画: 姣忓彴绌鸿皟10瀛楄妭鐘舵€佹暟鎹?```

### 绌鸿皟鐘舵€佹暟鎹В鏋?
鎴愬姛瑙ｆ瀽鍑?鍙扮┖璋冪殑瀹炴椂鐘舵€侊細

**绌鸿皟 #1锛?*
- 澶栨満鍦板潃锛?
- 鍐呮満鍦板潃锛?
- 鐢垫簮鐘舵€侊細鍏虫満
- 璁惧畾娓╁害锛?8掳C
- 杩愯妯″紡锛氬埗鍐?- 椋庨€燂細鑷姩
- 瀹ゆ俯锛?0掳C
- 鏁呴殰鐮侊細0

**绌鸿皟 #2锛?*
- 澶栨満鍦板潃锛?
- 鍐呮満鍦板潃锛?
- 鐢垫簮鐘舵€侊細鍏虫満
- 璁惧畾娓╁害锛?5掳C
- 杩愯妯″紡锛氬埗鍐?- 椋庨€燂細鑷姩
- 瀹ゆ俯锛?0掳C
- 鏁呴殰鐮侊細0

**绌鸿皟 #3锛?*
- 澶栨満鍦板潃锛?
- 鍐呮満鍦板潃锛?
- 鐢垫簮鐘舵€侊細寮€鏈?鉁?- 璁惧畾娓╁害锛?8掳C
- 杩愯妯″紡锛氬埗鍐?- 椋庨€燂細鑷姩
- 瀹ゆ俯锛?7掳C
- 鏁呴殰鐮侊細0

**绌鸿皟 #4锛?*
- 澶栨満鍦板潃锛?
- 鍐呮満鍦板潃锛?
- 鐢垫簮鐘舵€侊細鍏虫満
- 璁惧畾娓╁害锛?4掳C
- 杩愯妯″紡锛氭ā寮忕爜4锛堟湭鐭ユā寮忥級
- 椋庨€燂細鑷姩
- 瀹ゆ俯锛?0掳C
- 鏁呴殰鐮侊細0

### 鍏抽敭鍙戠幇

1. **鍗忚瀹屽叏鍖归厤锛?*
   - VRF绌鸿皟绯荤粺浣跨敤鏍囧噯Broadlink鍗忚
   - 鏃犻渶鐗规畩璁よ瘉鎴栫粦瀹?   - 鍝嶅簲鏍煎紡涓庡崥瀹㈡枃绔犳弿杩颁竴鑷?
2. **鐩存帴璁块棶鎴愬姛锛?*
   - 鍙互鐩存帴閫氳繃192.168.3.44:9999璁块棶
   - 鏃犻渶閫氳繃鍗氳仈缃戝叧锛?92.168.3.47锛?   - 缁曡繃浜嗕箣鍓嶇殑璁块棶鎺у埗闂

3. **鍔熻兘瀹屾暣锛?*
   - 鏌ヨ鍔熻兘宸查獙璇佹垚鍔?   - 鍙互鑾峰彇鎵€鏈夌┖璋冪殑瀹炴椂鐘舵€?   - 鍖呮嫭鐢垫簮銆佹俯搴︺€佹ā寮忋€侀閫熴€佸娓╃瓑淇℃伅

### 涓嬩竴姝ヨ鍒?
1. **鏇存柊Home Assistant缁勪欢锛?*
   - 淇敼缁勪欢閰嶇疆锛屼娇鐢↖P 192.168.3.44
   - 娴嬭瘯缁勪欢鏄惁鑳芥甯稿姞杞藉拰鏄剧ず绌鸿皟鐘舵€?
2. **瀹炵幇鎺у埗鍔熻兘锛?*
   - 娴嬭瘯鎺у埗鍛戒护锛堝紑鍏虫満銆佹俯搴﹁皟鑺傘€佹ā寮忓垏鎹級
   - 鏍规嵁鍗忚鏂囨。鏋勯€犳帶鍒跺寘

3. **瀹屽杽缁勪欢鍔熻兘锛?*
   - 瀹炵幇娓╁害璋冭妭
   - 瀹炵幇妯″紡鍒囨崲
   - 瀹炵幇椋庨€熸帶鍒?
### 鎶€鏈鐐?
**鎴愬姛鍏抽敭锛?*
- VRF绌鸿皟绯荤粺鐩存帴鎺ュ叆缃戠粶
- 浣跨敤姝ｇ‘鐨凚roadlink鍗忚鏍煎紡
- 绔彛9999姝ｇ‘寮€鏀?
**鍗忚楠岃瘉锛?*
- 鍙戦€佸ご閮細`55 aa`
- 鎺ユ敹澶撮儴锛歚aa 55`
- 闀垮害璁＄畻姝ｇ‘锛?瀛楄妭 big-endian锛?- Checksum璁＄畻姝ｇ‘

---

## 鍗佸洓銆侀泦鎴愭垚鍔?- Home Assistant瀹屽叏鎺у埗锛?026-06-03锛?
### 鍏抽敭绐佺牬

**闂鍙戠幇锛?*
涔嬪墠涓€鐩撮€氳繃鍗氳仈缃戝叧锛?92.168.3.47锛夊皾璇曡繛鎺ュけ璐ワ紝鍚庡彂鐜癡RF绌鸿皟绯荤粺鏈韩宸叉帴鍏ョ綉缁滐紙192.168.3.44锛夛紝鍙互鐩存帴璁块棶銆?
**鍗忚閿欒淇锛?*
鍒濆鐗堟湰鐨勬煡璇㈠寘payload鍙湁5瀛楄妭锛屽鑷碫RF绌鸿皟杩斿洖绌哄搷搴斻€?姝ｇ‘鐨刾ayload搴斾负6瀛楄妭锛?```python
payload = bytes([
    0x01,  # gateway_addr
    0x50,  # operation (鏌ヨ)
    0xff,  # ac_all (绌鸿皟鑼冨洿)
    0xff,  # outdoor_unit
    0xff,  # indoor_unit
    0xff   # 绗?瀛楄妭锛堟湭鐭ュ弬鏁帮紝鏂囨。涓湁锛?])
```

姝ｇ‘鐨勬煡璇㈠寘锛歚55aa00070150ffffffff4d`

### 闆嗘垚缁撴灉

**缁勪欢鐘舵€侊細**
- 鉁?4涓┖璋冨疄浣撴垚鍔熷垱寤?- 鉁?鐘舵€佹煡璇㈡垚鍔燂紙姣忓垎閽熻嚜鍔ㄦ洿鏂帮級
- 鉁?瀹ゆ俯銆佺洰鏍囨俯搴︺€佺數婧愮姸鎬佸疄鏃舵樉绀?- 鉁?杩愯妯″紡銆侀閫熺姸鎬佹纭槧灏?
**褰撳墠鐘舵€侊紙23:10锛夛細**
```
Unit 1: Power=False, Temp=30掳C, Target=28掳C, Mode=off
Unit 2: Power=False, Temp=29掳C, Target=25掳C, Mode=off
Unit 3: Power=False, Temp=27掳C, Target=28掳C, Mode=off
Unit 4: Power=False, Temp=30掳C, Target=24掳C, Mode=off
```

### 鎶€鏈疄鐜?
**鏂囦欢缁撴瀯锛?*
```
/config/custom_components/zhonghong/
鈹溾攢 manifest.json       (闆嗘垚瀹氫箟)
鈹溾攢 __init__.py         (鍒濆鍖?
鈹溾攢 const.py            (甯搁噺)
鈹斺攢 climate.py          (瀹屾暣Climate骞冲彴瀹炵幇)
```

**鏍稿績鍔熻兘锛?*
1. 鐘舵€佹煡璇紙`_query_status`锛?2. 鎺у埗鍛戒护锛坄_send_control`锛?3. 娓╁害璁剧疆锛坄async_set_temperature`锛?4. 妯″紡鍒囨崲锛坄async_set_hvac_mode`锛?5. 椋庨€熸帶鍒讹紙`async_set_fan_mode`锛?
**鍗忚鏄犲皠锛?*
- HVAC Mode: COOL(0), HEAT(1), DRY(2), FAN_ONLY(3/4)
- Fan Mode: auto(0), high(1), medium(2), low(4)

### 閰嶇疆鏂囦欢

**configuration.yaml锛?*
```yaml
climate:
  - platform: zhonghong
    host: 192.168.3.44
    port: 9999

logger:
  default: info
  logs:
    custom_components.zhonghong: debug
```

### 鎴愬姛瑕佺偣

1. **姝ｇ‘鐨処P鍦板潃锛?*
   - 浣跨敤VRF绌鸿皟绯荤粺IP锛?92.168.3.44锛?   - 鏃犻渶閫氳繃鍗氳仈缃戝叧

2. **姝ｇ‘鐨勫崗璁牸寮忥細**
   - Payload 6瀛楄妭锛堜笉鏄?瀛楄妭锛?   - Checksum璁＄畻锛歚sum(payload) & 0xff`

3. **姝ｇ‘鐨勫疄浣撳尮閰嶏細**
   - 鍐呮満鍦板潃浠?寮€濮嬶紙0-3锛?   - Unit缂栧彿浠?寮€濮嬶紙1-4锛?   - 鍖归厤閫昏緫锛歚indoor_unit_id == self._indoor_unit - 1`

4. **寮傛瀹炵幇锛?*
   - 浣跨敤`async_setup_platform`
   - 姝ｇ‘浣跨敤`asyncio.run_in_executor`
   - 姣忓垎閽熻嚜鍔ㄨ疆璇㈡洿鏂?
### 涓嬩竴姝ヤ紭鍖?
1. **娴嬭瘯鎺у埗鍔熻兘锛?*
   - 娴嬭瘯寮€鍏虫満鍛戒护
   - 娴嬭瘯娓╁害璋冭妭
   - 娴嬭瘯妯″紡鍒囨崲

2. **鎬ц兘浼樺寲锛?*
   - 鍑忓皯鏌ヨ棰戠巼锛堥伩鍏嶅苟鍙戣繛鎺ワ級
   - 缂撳瓨鐘舵€佹暟鎹?   - 浼樺寲杩炴帴姹?
3. **鍔熻兘澧炲己锛?*
   - 娣诲姞鏁呴殰鐮佹樉绀?   - 娣诲姞澶栨満鍦板潃鏄剧ず
   - 鏀寔鏇村杩愯妯″紡

4. **UI浼樺寲锛?*
   - 鑷畾涔夊疄浣撳悕绉?   - 娣诲姞璁惧淇℃伅
   - 闆嗘垚鍒癏omeKit

---

## 鍗佷簲銆佽俯鍧戠粡楠屼笌鍏抽敭鏁欒锛?026-06-03锛?
### 鏍稿績韪╁潙闂

**韪╁潙1锛氭枃妗ｄ腑鐨勬ā寮忔槧灏勫畾涔夋槸鍙嶇殑锛?*

鏂囨。涓畾涔夛細
```
瀛楄妭4: 杩愯妯″紡 (0=鍒跺喎, 1=鍒剁儹, 2=闄ゆ箍, 3=閫侀)
```

**瀹為檯姝ｇ‘鐨勬槧灏勶紙鏍规嵁鍗氬浠ｇ爜锛夛細**
```python
class StatusOperation(enum.Enum):
    COOL = 0x01      # 鍒跺喎
    DRY = 0x02       # 闄ゆ箍
    FAN_ONLY = 0x04  # 閫侀
    HEAT = 0x08      # 鍒剁儹
```

**鏁欒锛?* 涓嶈鐩茬洰鐩镐俊PDF鏂囨。锛岃閫氳繃瀹為檯鎶撳寘鏁版嵁楠岃瘉锛?
---

**韪╁潙2锛氭帶鍒跺懡浠ょ粨鏋勯敊璇紙鏈€鍏抽敭锛?*

**閿欒鐨勬帶鍒跺寘缁撴瀯锛堟垜鏈€鍒濈殑灏濊瘯锛夛細**
```
Payload: [gateway, func_code, ac_num, outdoor_unit, indoor_unit, ctrl_code]
```

**姝ｇ‘鐨勬帶鍒跺寘缁撴瀯锛堝叧閿彂鐜帮級锛?*
```
Header (4瀛楄妭): [gateway, func_code, ctrl_code, ac_num]
Payload (2瀛楄妭): [outdoor_unit, indoor_unit]
Checksum (1瀛楄妭)
```

**绀轰緥锛氳缃俯搴?2搴?*
```
Header: 01 32 16 01  (缃戝叧1, 娓╁害鎺у埗, 22搴? 1鍙?
Payload: 01 01      (澶栨満1, 鍐呮満1)
Checksum: 4c
瀹屾暣鍖? 55aa 0007 01321601 0101 4c
```

**鏁欒锛?* 蹇呴』涓ユ牸鎸夌収鍗忚搴撶殑瀹炵幇锛屼笉鑳借嚜宸辩寽娴嬬粨鏋勶紒

---

**韪╁潙3锛氭帶鍒跺懡浠ゅご閮ㄩ敊璇?*

鍗氬鏂囩珷涓啓鎺у埗鍛戒护浣跨敤 `aa 55` 澶撮儴锛屼絾瀹為檯娴嬭瘯鍙戠幇锛?- **姝ｇ‘鐨勬帶鍒跺懡浠ゅご閮細** `55 aa`锛堝拰鏌ヨ鍛戒护涓€鏍凤紒锛?- **鍗氬鏂囩珷鐨勬弿杩版湁璇鎬э紒**

**鏁欒锛?* 鍗氬鏂囩珷鍙兘鏈夐敊璇紝瑕佸疄闄呮祴璇曢獙璇侊紒

---

**韪╁潙4锛氭帶鍒跺懡浠ら渶瑕佸垎寮€鍙戦€?*

涓嶈兘鍦ㄤ竴涓寘閲屽悓鏃惰缃數婧愩€佹俯搴︺€佹ā寮忋€侀閫熴€?
**姝ｇ‘鐨勬帶鍒舵柟寮忥細**
```python
# 1. 鍏虫満 CTL_POWER = 0x31
send_control(0x31, 0x00)

# 2. 璁剧疆娓╁害 CTL_TEMPERATURE = 0x32
send_control(0x32, 22)

# 3. 璁剧疆妯″紡 CTL_OPERATION = 0x33
send_control(0x33, 0x01)  # COOL

# 4. 璁剧疆椋庨€?CTL_FAN_MODE = 0x34
send_control(0x34, 0x00)  # AUTO

# 5. 寮€鏈?CTL_POWER = 0x31
send_control(0x31, 0x01)
```

**鏁欒锛?* 涓嶅悓鍙傛暟闇€瑕佺敤涓嶅悓鐨勬搷浣滅爜鍒嗗埆鎺у埗锛?
---

**韪╁潙5锛歅ayload闀垮害閿欒**

鏌ヨ鍖卲ayload搴旇鏄?瀛楄妭锛屼笉鏄?瀛楄妭锛?
**閿欒鐨刾ayload锛?*
```python
payload = bytes([0x01, 0x50, 0xff, 0xff, 0xff])  # 5瀛楄妭
```

**姝ｇ‘鐨刾ayload锛?*
```python
payload = bytes([0x01, 0x50, 0xff, 0xff, 0xff, 0xff])  # 6瀛楄妭
```

姝ｇ‘鏌ヨ鍖咃細`55aa00070150ffffffff4d`

**鏁欒锛?* 瑕佷粩缁嗗姣斿疄闄呮垚鍔熺殑閫氫俊鏁版嵁锛?
---

### 鏈€缁堝弬鑰冩枃妗ｆ寚寮?
**鏍稿績鍙傝€冩枃妗ｏ細**

1. **GitHub浠撳簱 - 鍗氬浣滆€呯殑淇敼鐗堬紙鏈€閲嶈锛夛細**
   - 浠撳簱锛歨ttps://github.com/azureology/ZhongHongHVAC
   - 鍒嗘敮锛歜roadlink
   - **鍏抽敭鏂囦欢锛?*
     - `zhong_hong_hvac/protocol.py` - 鍗忚瀹氫箟锛屾ā寮忔槧灏?     - `zhong_hong_hvac/hvac.py` - 鎺у埗鍛戒护瀹炵幇
     - `zhong_hong_hvac/helper.py` - 鏍￠獙鍜岃绠?   
2. **鍗氬鏂囩珷锛堝弬鑰冧絾瑕佹敞鎰忛獙璇侊級锛?*
   - 閾炬帴锛歨ttps://www.cnblogs.com/azureology/p/18979295
   - 鎻愪緵浜咮roadlink瀹氬埗鍗忚鐨勫ご閮ㄦ牸寮?   - **娉ㄦ剰锛?* 鏂囦腑鎺у埗鍛戒护澶撮儴鎻忚堪鏈夎瀵兼€э紝瀹為檯搴斾娇鐢?`55 aa`

3. **鍘熺増ZhongHongHVAC搴擄紙瀵规瘮鍙傝€冿級锛?*
   - 浠撳簱锛歨ttps://github.com/crhan/ZhongHongHVAC
   - 鏍囧噯涓紭鍗忚瀹炵幇
   - 鐢ㄤ簬鐞嗚В鍩烘湰鍗忚缁撴瀯

4. **鍗忚PDF鏂囨。锛堣皑鎱庡弬鑰冿級锛?*
   - 閾炬帴锛歨ttps://github.com/crhan/ZhongHongHVAC/blob/master/doc/涓ぎ绌鸿皟闆嗘帶鏈夌嚎鎺ュ彛鍗忚锛圱CP锛?pdf
   - **璀﹀憡锛?* 鏂囨。涓殑妯″紡鏄犲皠瀹氫箟鏄敊鐨勶紒

**鏈€缁堝疄鐜板弬鑰冮『搴忥細**
1. 鏌ョ湅 `azureology/ZhongHongHVAC` 鐨?`protocol.py` 浜嗚В姝ｇ‘鐨勬ā寮忔槧灏?2. 鏌ョ湅 `hvac.py` 鐨?`_ctrl_ac` 鏂规硶浜嗚В鎺у埗鍛戒护缁撴瀯
3. 鏌ョ湅鍗氬鏂囩珷浜嗚ВBroadlink瀹氬埗澶撮儴
4. **瀹為檯娴嬭瘯楠岃瘉鎵€鏈夌粨璁猴紒**

---

### 鍏抽敭浠ｇ爜鐗囨鍙傝€?
**姝ｇ‘鐨勬ā寮忔槧灏勶紙鏉ヨ嚜protocol.py锛夛細**
```python
class StatusOperation(enum.Enum):
    COOL = 0x01      # 鍒跺喎
    DRY = 0x02       # 闄ゆ箍
    FAN_ONLY = 0x04  # 閫侀
    HEAT = 0x08      # 鍒剁儹

class StatusFanMode(enum.Enum):
    AUTO = 0x00
    HIGH = 0x01
    MID = 0x02
    LOW = 0x04

class FuncCode(enum.Enum):
    STATUS = 0x50
    CTL_POWER = 0x31
    CTL_TEMPERATURE = 0x32
    CTL_OPERATION = 0x33
    CTL_FAN_MODE = 0x34
```

**姝ｇ‘鐨勬帶鍒跺懡浠ょ粨鏋勶紙鏉ヨ嚜hvac.py锛夛細**
```python
def _ctrl_ac(self, func_code, ctrl_code):
    request_data = protocol.AcData()
    request_data.header = protocol.Header(
        self.gw_addr, func_code, ctrl_code, protocol.CtlStatus.ONE
    )
    request_data.add(self.ac_addr)
    self.send(request_data)
```

瑙ｆ瀽涓哄瓧鑺傦細
```
Header: [gw_addr, func_code, ctrl_code, ac_num]
Payload: [outdoor_unit, indoor_unit]
Checksum: sum(header + payload) & 0xff
```

---

### 娴嬭瘯楠岃瘉鐨勯噸瑕佹€?
**鎵€鏈夌粨璁哄繀椤婚€氳繃瀹為檯娴嬭瘯楠岃瘉锛?*
- 鉁?鏌ヨ鍖呮牸寮?- 閫氳繃瀹為檯鎶撳寘楠岃瘉
- 鉁?妯″紡鏄犲皠 - 閫氳繃瀹為檯鐘舵€佹暟鎹獙璇?- 鉁?鎺у埗鍛戒护缁撴瀯 - 閫氳繃瀹為檯鎺у埗娴嬭瘯楠岃瘉
- 鉁?鎺у埗鍛戒护澶撮儴 - 閫氳繃鍙戦€佹祴璇曢獙璇?
**涓嶈鍋囪锛岃娴嬭瘯锛?*

---

## 鍗佸叚銆佹渶缁堥泦鎴愭垚鏋滐紙2026-06-03锛?
### Home Assistant缁勪欢鐘舵€?
**鍔熻兘瀹屾暣鎬э細**
- 鉁?鐘舵€佹煡璇紙姣忓垎閽熻嚜鍔ㄦ洿鏂帮級
- 鉁?鐢垫簮鎺у埗锛堝紑鍏虫満锛?- 鉁?娓╁害鎺у埗锛?6-30搴︼級
- 鉁?妯″紡鎺у埗锛堝埗鍐?鍒剁儹/闄ゆ箍/閫侀锛?- 鉁?椋庨€熸帶鍒讹紙鑷姩/楂橀€?涓€?浣庨€燂級

**褰撳墠杩愯鐘舵€侊紙23:48锛夛細**
```
Unit 1: 寮€鏈? 28掳C鐩爣, 鍒跺喎, 瀹ゆ俯28掳C
Unit 2: 寮€鏈? 22掳C鐩爣, 鍒跺喎, 瀹ゆ俯29掳C
Unit 3: 鍏虫満
Unit 4: 鍏虫満
```

### 缁勪欢浠ｇ爜褰掓。

**瀹屾暣缁勪欢浠ｇ爜宸蹭繚瀛樺埌锛?*
```
D:\5_N\mynote\鍗氳仈瀹氬埗鐨勪腑寮榲rf鎺ュ叆ha\
鈹溾攢 custom_components/zhonghong/
鈹?  鈹溾攢 climate.py       (瀹屾暣Climate骞冲彴瀹炵幇)
鈹?  鈹溾攢 manifest.json    (闆嗘垚瀹氫箟)
鈹?  鈹溾攢 __init__.py      (鍒濆鍖?
鈹?  鈹斺攢 const.py         (甯搁噺瀹氫箟)
鈹溾攢 test_scripts/        (娴嬭瘯鑴氭湰褰掓。)
鈹?  鈹溾攢 test_vrf_broadlink.py
鈹?  鈹溾攢 test_separate_control.py
鈹?  鈹溾攢 test_correct_structure.py
鈹?  鈹斺攢 鍏朵粬娴嬭瘯鑴氭湰...
鈹斺攢 README.md            (浣跨敤璇存槑)
```

### 鍏抽敭鎴愬姛瑕佺礌鎬荤粨

1. **姝ｇ‘鐨勭綉缁滆闂矾寰勶細**
   - VRF绌鸿皟绯荤粺鐩磋繛锛?92.168.3.44锛?   - 鏃犻渶閫氳繃鍗氳仈缃戝叧锛?92.168.3.47锛?
2. **姝ｇ‘鐨勫崗璁疄鐜帮細**
   - 鍙傝€冨崥瀹綔鑰呯殑Broadlink淇敼鐗?   - 涓ユ牸閬靛畧鎺у埗鍛戒护缁撴瀯
   - 浣跨敤姝ｇ‘鐨勬ā寮忔槧灏?
3. **瀹為檯娴嬭瘯楠岃瘉锛?*
   - 鎵€鏈夊亣璁鹃兘缁忚繃娴嬭瘯楠岃瘉
   - 涓嶇洸鐩浉淇℃枃妗ｆ弿杩?
---

## 鍗佷竷銆佹渶缁堜慨姝?- 鍘绘帀鐢垫簮寰幆锛?026-06-04锛?
### 闂鍙戠幇

HA缁勪欢杩愯鍚庡彂鐜颁袱涓棶棰橈細
1. 妯″紡鍒囨崲鏃舵樉绀洪敊璇紙鍒跺喎鏄剧ず涓洪€侀锛?2. 涓嬪彂鍏抽棴/鍒跺喎娌℃湁鐢熸晥

### 鏍瑰洜鍒嗘瀽

**閿欒閫昏緫锛堟棫鐗?async_set_hvac_mode锛夛細**
```
鍏虫満 鈫?绛?s 鈫?璁炬ā寮?鈫?璁炬俯搴?鈫?璁鹃閫?鈫?绛?s 鈫?寮€鏈?```

**闂锛?* 鍏虫満鍚庡啀寮€鏈猴紝VRF浼氳嚜鍔ㄦ仮澶嶉粯璁ゆā寮忥紝瑕嗙洊涔嬪墠璁剧疆鐨勬ā寮忓€硷紒

### 瑙ｅ喅鏂规

**鍘绘帀鐢垫簮寰幆锛岀洿鎺ヤ笅鍙戝懡浠わ細**
```python
async def async_set_hvac_mode(self, hvac_mode):
    if hvac_mode == HVACMode.OFF:
        # 鍙渶鍏崇數婧?        self._send_control(0x31, 0x00)
    else:
        self._power_state = True
        # 鐩存帴涓嬪彂妯″紡锛屼笉寰幆鐢垫簮锛?        mode_code = REVERSE_HVAC_MODE_MAP.get(hvac_mode, 1)
        self._send_control(0x33, mode_code)
```

**娴嬭瘯楠岃瘉锛?026-06-04 00:17锛夛細**
- 涓嬪彂鍒跺喎 + 23搴︼紝涓嶅惊鐜數婧?- 缁撴灉锛氣渽 鍒跺喎(1) + 23掳C + 鑷姩椋庨€?- 鏃ч€昏緫锛堝叧鏈衡啋寮€鏈猴級锛氣潓 妯″紡澶嶄綅

### 鍏抽敭鏁欒

**韪╁潙6锛氫笉瑕佸惊鐜數婧愶紒**

鍒囨崲妯″紡/娓╁害鏃讹紝鐩存帴涓嬪彂瀵瑰簲鍛戒护鍗冲彲锛?- 妯″紡鍙樻洿 鈫?鍙?`CTL_OPERATION (0x33)`
- 娓╁害鍙樻洿 鈫?鍙?`CTL_TEMPERATURE (0x32)`
- 椋庨€熷彉鏇?鈫?鍙?`CTL_FAN_MODE (0x34)`
- 浠呭叧鏈?鈫?鍙?`CTL_POWER (0x31, ctrl=0)`

**涓嶉渶瑕佸叧鏈衡啋璁剧疆鈫掑紑鏈虹殑娴佺▼锛屽叧鏈哄悗鍐嶅紑鏈轰笉浼氬簲鐢ㄤ箣鍓嶇殑璁剧疆锛?*

---

## 鍗佸叓銆佽ˉ鍏呬慨姝?- 妯″紡鍒囨崲蹇呴』杩藉姞寮€鏈哄懡浠わ紙2026-06-04锛?
### 闂鍙戠幇

涓婁竴涓慨姝ｈВ鍐充簡"寰幆鐢垫簮瀵艰嚧妯″紡澶嶄綅"锛屼絾鍙堝紩鍏ユ柊闂锛?- 鉁?绌鸿皟杩愯鏃跺垏鎹㈡ā寮忔甯革紙鍒跺喎鈬勯€侀锛?- 鉂?绌鸿皟鍏虫満鐘舵€佷笅鍒囨崲鍒拌繍琛屾ā寮忎笉鐢熸晥

### 鏍瑰洜鍒嗘瀽

**褰撳墠閫昏緫锛堝崄涓冧慨姝ｇ増锛夛細**
```python
async def async_set_hvac_mode(self, hvac_mode):
    if hvac_mode == HVACMode.OFF:
        self._send_control(0x31, 0x00)  # 鍏崇數婧?    else:
        self._send_control(0x33, mode_code)  # 鍙妯″紡锛屾病寮€鍙戞満锛?```

鐐?鍏抽棴"鍚庣┖璋冩柇鐢碉紝鍐嶇偣"閫侀"鏃跺彧鍙戜簡 `CTL_OPERATION ctrl=4`锛孷RF鍦ㄥ叧鏈虹姸鎬佷笅鏀跺埌妯″紡鍛戒护涓嶄細鑷姩寮€鏈衡€斺€旀ā寮忚浜嗕絾娌￠€氱數銆?
### 瑙ｅ喅鏂规

鍦ㄦā寮忚缃悗杩藉姞 `CTL_POWER ON`锛?
```python
    else:
        self._power_state = True
        mode_code = REVERSE_HVAC_MODE_MAP.get(hvac_mode, 1)
        self._send_control(0x33, mode_code)   # 鈶?璁炬ā寮?        await asyncio.sleep(0.5)
        self._send_control(0x31, 0x01)        # 鈶?寮€鏈?```

**娴嬭瘯楠岃瘉锛?026-06-04 00:34锛夛細**
- 鍏抽棴 鈫?閫侀锛氣渽 鎴愬姛锛堝叧鏈虹姸鎬佸垏鎹㈠埌閫侀骞跺紑鏈猴級
- 鍏抽棴 鈫?鍒跺喎23掳C锛氣渽 鎴愬姛

### 鏈€缁堟帶鍒跺垎鏀€昏

| 鐢ㄦ埛鎿嶄綔 | 鍙戦€佺殑鍛戒护锛堟寜椤哄簭锛?|
|---|---|
| 鍏抽棴 | `CTL_POWER(0x31) ctrl=0` |
| 鍒跺喎/鍒剁儹/閫侀/闄ゆ箍 | 鈶?`CTL_OPERATION(0x33)` 鈫?鈶?sleep(0.5s) 鈫?鈶?`CTL_POWER(0x31) ctrl=1` |
| 璋冩俯搴?| `CTL_TEMPERATURE(0x32)` |
| 璋冮閫?| `CTL_FAN_MODE(0x34)` |

### 鍏抽敭鏁欒

**韪╁潙7锛氭ā寮忓垏鎹㈠繀椤诲寘鍚紑鏈哄懡浠わ紒**

- 鉂?鍙彂妯″紡 鈫?绌鸿皟鍏虫満鏃朵笉鐢熸晥
- 鉂?鍏虫満鈫掕鍙傛暟鈫掑紑鏈?鈫?妯″紡琚浣?- 鉁?璁炬ā寮?鈫?寮€鏈?鈫?姝ｇ‘鐢熸晥

鍗忚灞傞潰姣忎釜 `CTL_*` 鍛戒护鐙珛锛屾棤娉曞悎骞躲€備竴涓?`_ctrl_ac` 鍙兘鍙戜竴涓搷浣滅爜銆?
---

## 鍗佷節銆佹ā寮忔槧灏勯獙璇侊紙2026-06-04锛?
### 娴嬭瘯鏂规硶

閫氳繃绌鸿皟闈㈡澘閫愪釜璁剧疆4绉嶈繍琛屾ā寮忥紝鏌ヨVRF杩斿洖鐨勬ā寮忕爜锛屼笌GitHub浠ｇ爜涓殑瀹氫箟閫愪竴姣斿銆?
### 楠岃瘉缁撴灉

| 闈㈡澘鎿嶄綔 | VRF杩斿洖 mode | GitHub瀹氫箟 | 缁撹 |
|---|---|---|---|
| 鍒跺喎 | 1 | COOL=1 | 鉁?鍖归厤 |
| 闄ゆ箍 | 2 | DRY=2 | 鉁?鍖归厤 |
| 閫侀 | 4 | FAN_ONLY=4 | 鉁?鍖归厤 |
| 鍒剁儹 | 8 | HEAT=8 | 鉁?鍖归厤 |

**缁撹锛?* GitHub浠撳簱 `azureology/ZhongHongHVAC` 涓?`protocol.py` 鐨?`StatusOperation` 瀹氫箟瀹屽叏姝ｇ‘銆備箣鍓嶅嚭鐜扮殑"HA鏄剧ず閫侀銆侀潰鏉挎樉绀哄埗鍐?闂锛屾槸鍥犱负 `CTL_OPERATION` 鍛戒护鏈VRF鐪熸鎵ц锛堝苟鍙戣繛鎺ユ姠鍗犲鑷达級锛屼笉鏄槧灏勯敊璇€?
### 椋庨€熸槧灏勫緟楠岃瘉

闈㈡澘"浣庨閫?鏃禫RF杩斿洖 fan=0锛孏itHub瀹氫箟 LOW=4銆丄UTO=0銆傚彲鑳芥鍨嬪彿闈㈡澘鐨?浣?瀹為檯瀵瑰簲"鑷姩"锛屾垨椋庨€熺爜鏈夊樊寮傘€傚緟鍚庣画楠岃瘉銆?
---

## 浜屽崄銆佹€ц兘浼樺寲 - 瑙ｅ喅寤惰繜涓庡懡浠や涪澶憋紙2026-06-04锛?
### 闂鍒嗘瀽

1. **HA UI 寤惰繜澶э細** 鍛戒护鍙戝嚭鍚庯紝HA瑕佺瓑涓嬫杞锛堟渶闀?0s锛夋墠鍒锋柊鐣岄潰
2. **杩炵画鍛戒护涓㈠け锛?* 蹇€熻繛鐐规俯搴︽椂锛屽悗缁懡浠よVRF蹇界暐銆?   - 4涓疄浣撳悇鑷嫭绔嬪紑TCP杩炴帴锛岃疆璇㈠拰鎺у埗鍛戒护骞跺彂鎶㈠崰VRF
   - VRF涓€娆″彧鑳藉鐞嗕竴涓繛鎺ワ紝鍚庢潵鐨勫懡浠よ涓㈠純
   - `_refresh_state` 鍦ㄥ懡浠ゅ彂鍑哄悗绔嬪嵆鏌ヨ锛孷RF灏氭湭澶勭悊瀹屾瘯锛岃鍒版棫鍊艰鐩栦簡璁惧畾鍊?
3. **娓╁害姝ヨ繘闂锛?* 婊戝潡鍔犲噺鍙锋瘡娆÷?.5掳C锛屽疄闄呯┖璋冨彧鏀寔鏁存暟

### 瑙ｅ喅鏂规

**1. 鍏ㄥ眬绾跨▼閿侊紙`threading.Lock`锛夛細**
```python
_lock = threading.Lock()

def _send_control(self, func_code, ctrl_code):
    with _lock:
        sock.connect(...)
        sock.send(packet)
    # 鎵€鏈夊疄浣撶殑socket鎿嶄綔涓茶鍖?
def _query_status(self):
    with _lock:
        sock.connect(...)
    # 杞涔熻閿佷繚鎶わ紝涓嶆姠鍗犳帶鍒跺懡浠?```

**2. 鎺у埗鍛戒护鍚庡欢杩熷埛鏂帮細**
```python
async def _refresh_state(self):
    await asyncio.sleep(1.5)          # 绛夊緟VRF澶勭悊鍛戒护
    await ...run_in_executor(_query_status)  # 鏌ヨ鏈€鏂扮姸鎬?    self.async_write_ha_state()       # 绔嬪嵆鏇存柊HA鐣岄潰
```

**3. 娓╁害姝ヨ繘鏁存暟锛?*
```python
_attr_target_temperature_step = 1
```

### 鏁堟灉楠岃瘉锛?1:07锛?
- 浠嶩A璁?3掳C锛氣渽 鍗虫椂鐢熸晥锛孒A鐣岄潰1.5s鍚庡埛鏂?- 蹇€熻繛鐐规俯搴︼細鉁?姣忔鍛戒护鎺掗槦鍙戦€侊紝涓嶅啀涓㈠け

### 鏈€缁?HA 鎺у埗寤惰繜

| 鐜妭 | 鑰楁椂 |
|---|---|
| HA UI 鈫?鍛戒护鍙戝嚭 | ~5ms |
| 鍛戒护鍙戝嚭 鈫?VRF澶勭悊 | ~1.5s |
| VRF澶勭悊 鈫?HA鍒锋柊 | ~0s锛堜富鍔ㄦ媺鍙栵級 |
| **鎬诲欢杩?* | **绾?.5绉?* |

### 韪╁潙8锛氬懡浠ゅ彂鍑哄悗涓嶈兘绔嬪嵆鏌ヨ鐘舵€侊紒

VRF澶勭悊鎺у埗鍛戒护闇€瑕佺害1-2绉掞紝濡傛灉绔嬪嵆鏌ヨ浼氳鍒版棫鍊硷紝鏃у€艰鐩?`_target_temperature` 瀵艰嚧HA鐣岄潰鏄剧ず涓嶆洿鏂般€傝В鍐虫柟妗堟槸鍛戒护鍙戝嚭鍚?`asyncio.sleep(1.5)` 鍐嶆煡璇€?
---

**鏂囨。缁撴潫**  
**鍒涘缓鏃堕棿锛?* 2026-05-31 20:30  
**鏈€鍚庢洿鏂帮細** 2026-06-04 01:10  
**淇濆瓨浣嶇疆锛?* D:\5_N\mynote\ZhongHong_VRV绌鸿皟闆嗘垚灏濊瘯鎬荤粨.md  
**鐘舵€侊細** 鉁?瀹屽叏鎴愬姛锛丠ome Assistant鍙畬鍏ㄦ帶鍒剁┖璋冿紙寮€鍏炽€佹俯搴︺€佹ā寮忋€侀閫燂級  
**鐘舵€侊細** 鉁?瀹屽叏鎴愬姛锛丠ome Assistant鍙畬鍏ㄦ帶鍒剁┖璋冿紙寮€鍏炽€佹俯搴︺€佹ā寮忋€侀閫燂級
