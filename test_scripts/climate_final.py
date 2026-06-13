"""ZhongHong HVAC Climate Platform - Optimized Version"""

import socket
import struct
import logging
import asyncio
import threading
from homeassistant.components.climate import ClimateEntity
from homeassistant.const import UnitOfTemperature, ATTR_TEMPERATURE
from homeassistant.components.climate.const import HVACMode, HVACAction, ClimateEntityFeature

_LOGGER = logging.getLogger(__name__)

DOMAIN = "zhonghong"

# 全局锁：所有socket操作串行化，防止并发抢占VRF
_lock = threading.Lock()

HVAC_MODE_MAP = {
    1: HVACMode.COOL,
    2: HVACMode.DRY,
    4: HVACMode.FAN_ONLY,
    8: HVACMode.HEAT,
}

REVERSE_HVAC_MODE_MAP = {v: k for k, v in HVAC_MODE_MAP.items()}

FAN_MODE_MAP = {
    0: "auto",
    1: "high",
    2: "medium",
    4: "low",
}

REVERSE_FAN_MODE_MAP = {v: k for k, v in FAN_MODE_MAP.items()}


class ZhongHongClimate(ClimateEntity):
    """ZhongHong HVAC climate device."""
    
    _attr_temperature_unit = UnitOfTemperature.CELSIUS
    _attr_hvac_modes = [HVACMode.COOL, HVACMode.HEAT, HVACMode.DRY, HVACMode.FAN_ONLY, HVACMode.OFF]
    _attr_fan_modes = ["auto", "high", "medium", "low"]
    _attr_supported_features = ClimateEntityFeature.TARGET_TEMPERATURE | ClimateEntityFeature.FAN_MODE
    _attr_min_temp = 16
    _attr_max_temp = 30
    _attr_target_temperature_step = 1
    
    def __init__(self, host, port, indoor_unit, gateway_addr=1):
        self._host = host
        self._port = port
        self._indoor_unit = indoor_unit
        self._gateway_addr = gateway_addr
        self._available = False
        
        self._attr_name = f"VRV AC Unit {indoor_unit}"
        self._attr_unique_id = f"zhonghong_vrv_{indoor_unit}"
        
        self._current_temperature = None
        self._target_temperature = None
        self._hvac_mode = HVACMode.OFF
        self._fan_mode = "auto"
        self._power_state = False
        self._outdoor_unit = 1
        self._fault_code = None
        
    @property
    def current_temperature(self):
        return self._current_temperature
    
    @property
    def target_temperature(self):
        return self._target_temperature
    
    @property
    def hvac_mode(self):
        return self._hvac_mode
    
    @property
    def fan_mode(self):
        return self._fan_mode
    
    @property
    def hvac_action(self):
        if not self._power_state:
            return HVACAction.OFF
        if self._hvac_mode == HVACMode.COOL:
            return HVACAction.COOLING
        elif self._hvac_mode == HVACMode.HEAT:
            return HVACAction.HEATING
        elif self._hvac_mode == HVACMode.DRY:
            return HVACAction.DRYING
        elif self._hvac_mode == HVACMode.FAN_ONLY:
            return HVACAction.FAN
        return HVACAction.IDLE
    
    def _construct_query_packet(self):
        payload = bytes([0x01, 0x50, 0xff, 0xff, 0xff, 0xff])
        checksum = sum(payload) & 0xff
        return bytes([0x55, 0xaa]) + struct.pack('>H', len(payload) + 1) + payload + bytes([checksum])
    
    def _send_control(self, func_code, ctrl_code):
        header = bytes([self._gateway_addr, func_code, ctrl_code, 0x01])
        payload = bytes([self._outdoor_unit, self._indoor_unit - 1])
        checksum = sum(header + payload) & 0xff
        length = len(header) + len(payload) + 1
        packet = bytes([0x55, 0xaa]) + struct.pack('>H', length) + header + payload + bytes([checksum])
        
        _LOGGER.info(f"[ZhongHong] Unit {self._indoor_unit}: Send ctrl func=0x{func_code:02x} ctrl={ctrl_code}")
        
        with _lock:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            try:
                sock.connect((self._host, self._port))
                sock.send(packet)
                return True
            except Exception as e:
                _LOGGER.error(f"[ZhongHong] Unit {self._indoor_unit}: Send error: {e}")
                return False
            finally:
                sock.close()
    
    def _query_status(self):
        query = self._construct_query_packet()
        
        with _lock:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(5)
            try:
                sock.connect((self._host, self._port))
                sock.send(query)
                response = sock.recv(1024)
            except Exception as e:
                _LOGGER.error(f"[ZhongHong] Unit {self._indoor_unit}: Query error: {e}")
                self._available = False
                return False
            finally:
                sock.close()
        
        if len(response) == 0 or response[:2] != bytes([0xaa, 0x55]):
            self._available = False
            return False
        
        payload = response[4:]
        if len(payload) < 4:
            self._available = False
            return False
        
        ac_count = payload[3]
        
        for i in range(ac_count):
            offset = 4 + i * 10
            if offset + 10 > len(payload):
                break
            unit_data = payload[offset:offset+10]
            if unit_data[1] == self._indoor_unit - 1:
                self._outdoor_unit = unit_data[0]
                power_state = unit_data[2]
                self._target_temperature = unit_data[3]
                mode = unit_data[4]
                fan_speed = unit_data[5]
                self._current_temperature = unit_data[6]
                self._fault_code = unit_data[7]
                
                self._power_state = (power_state == 1)
                if self._power_state:
                    self._hvac_mode = HVAC_MODE_MAP.get(mode, HVACMode.COOL)
                else:
                    self._hvac_mode = HVACMode.OFF
                self._fan_mode = FAN_MODE_MAP.get(fan_speed, "auto")
                self._available = True
                self._attr_available = True
                
                _LOGGER.info(
                    f"[ZhongHong] Unit {self._indoor_unit}: "
                    f"Power={self._power_state} Target={self._target_temperature}C Mode={self._hvac_mode}"
                )
                return True
        
        self._available = False
        return False
    
    async def _refresh_state(self):
        """控制命令后延迟刷状态"""
        await asyncio.sleep(1.5)
        await asyncio.get_event_loop().run_in_executor(None, self._query_status)
        self.async_write_ha_state()
    
    async def async_update(self):
        await asyncio.get_event_loop().run_in_executor(None, self._query_status)
    
    async def async_set_temperature(self, **kwargs):
        temperature = kwargs.get(ATTR_TEMPERATURE)
        if temperature is not None:
            self._target_temperature = int(temperature)
            _LOGGER.info(f"[ZhongHong] Unit {self._indoor_unit}: async_set_temperature -> {self._target_temperature}C")
            await asyncio.get_event_loop().run_in_executor(
                None, self._send_control, 0x32, self._target_temperature
            )
            await self._refresh_state()
    
    async def async_set_hvac_mode(self, hvac_mode):
        _LOGGER.info(f"[ZhongHong] Unit {self._indoor_unit}: async_set_hvac_mode -> {hvac_mode}")
        self._hvac_mode = hvac_mode
        
        if hvac_mode == HVACMode.OFF:
            self._power_state = False
            await asyncio.get_event_loop().run_in_executor(
                None, self._send_control, 0x31, 0x00
            )
        else:
            self._power_state = True
            mode_code = REVERSE_HVAC_MODE_MAP.get(hvac_mode, 1)
            await asyncio.get_event_loop().run_in_executor(
                None, self._send_control, 0x33, mode_code
            )
            await asyncio.sleep(0.5)
            await asyncio.get_event_loop().run_in_executor(
                None, self._send_control, 0x31, 0x01
            )
        await self._refresh_state()
    
    async def async_set_fan_mode(self, fan_mode):
        self._fan_mode = fan_mode
        fan_code = REVERSE_FAN_MODE_MAP.get(fan_mode, 0)
        _LOGGER.info(f"[ZhongHong] Unit {self._indoor_unit}: async_set_fan_mode -> {fan_mode}")
        await asyncio.get_event_loop().run_in_executor(
            None, self._send_control, 0x34, fan_code
        )
        await self._refresh_state()


async def async_setup_platform(hass, config, async_add_entities, discovery_info=None):
    host = config.get("host")
    port = config.get("port", 9999)
    _LOGGER.info(f"[ZhongHong] Setting up platform: {host}:{port}")
    entities = []
    for i in range(1, 5):
        entities.append(ZhongHongClimate(host, port, i))
    async_add_entities(entities)
    _LOGGER.info(f"[ZhongHong] Added {len(entities)} entities")