from pydantic import BaseModel
from typing import Optional, List, Any, Union
from uuid import uuid4, UUID


# ──────── COMMON MODELS ────────

class ProxyAttr(BaseModel):
    id: Optional[Union[bytes, str, UUID]] = uuid4()
    flow: Optional[str] = ""

class Proxies(BaseModel):
    vmess: ProxyAttr
    vless: ProxyAttr

class Inbounds(BaseModel):
    vless: List[str] = []
    vmess: List[str] = []

class Admin(BaseModel):
    username: str
    is_sudo: bool
    telegram_id: Optional[Union[str, int]] = None
    discord_webhook: Optional[Union[str, int]] = None
    users_usage: int


# ──────── BASE USER ────────

class UserBase(BaseModel):
    status: Optional[str] = 'active'
    username: str
    note: Optional[str] = "mmd-v2rayhub-telegram-bot"
    proxies: Proxies
    data_limit: int
    expire: int
    data_limit_reset_strategy: str = "no_reset"
    inbounds: Inbounds


# ──────── REQUEST ────────

class UserCreate(UserBase):
    pass
    


# ──────── RESPONSE ────────

class UserRead(UserBase):
    sub_updated_at: Optional[Any] = None
    sub_last_user_agent: Optional[Any] = None
    online_at: Optional[Any] = None
    on_hold_expire_duration: Optional[Any] = None
    on_hold_timeout: Optional[Any] = None
    auto_delete_in_days: Optional[Any] = None
    next_plan: Optional[Any] = None
    used_traffic: int
    lifetime_used_traffic: int
    created_at: str
    links: List[str] = []
    subscription_url: str
    excluded_inbounds: Inbounds
    admin: Admin
    
    
    
class UserModify:
    ...
    













"""
Requests: 
{
  "status": "active",
  "username": "mmd-test_ajskdnkjasndasda",
  "note": "test",
  "proxies": {
    "vmess": {},
    "vless": {
      "flow": ""
    }
  },
  "data_limit": 10737418240,
  "expire": 1754080199,
  "data_limit_reset_strategy": "no_reset",
  "inbounds": {
    "vmess": [
      "VMESS TCP NOTLS info"
    ],
    "vless": [
      "VLESS WS Header NoTLS",
      "VLESS TCP REALITY",
      "VLESS TCP Header NoTLS info"
    ]
  }
}

Response:
{
    "proxies": {
        "vmess": {
            "id": "ef898fa0-ac93-4c34-91bd-240c356a019e"
        },
        "vless": {
            "id": "be4fa3fe-2eef-4bdc-a6f7-a366ba055a3b",
            "flow": ""
        }
    },
    "expire": 1754080199,
    "data_limit": 10737418240,
    "data_limit_reset_strategy": "no_reset",
    "inbounds": {
        "vmess": [
            "VMESS TCP NOTLS info"
        ],
        "vless": [
            "VLESS WS Header NoTLS",
            "VLESS TCP REALITY",
            "VLESS TCP Header NoTLS info"
        ]
    },
    "note": "test",
    "sub_updated_at": null,
    "sub_last_user_agent": null,
    "online_at": null,
    "on_hold_expire_duration": null,
    "on_hold_timeout": null,
    "auto_delete_in_days": null,
    "next_plan": null,
    "username": "mmd-test_ajskdnkjasndasda",
    "status": "active",
    "used_traffic": 0,
    "lifetime_used_traffic": 0,
    "created_at": "2025-07-01T07:15:41",
    "links": [
        "vmess://eyJhZGQiOiAiaW5mby56aXBmbHkub3JnIiwgImFpZCI6ICIwIiwgImhvc3QiOiAiIiwgImlkIjogImVmODk4ZmEwLWFjOTMtNGMzNC05MWJkLTI0MGMzNTZhMDE5ZSIsICJuZXQiOiAidGNwIiwgInBhdGgiOiAiIiwgInBvcnQiOiAzNSwgInBzIjogIlx1ZDgzZFx1ZGNlNiA6XHVkODNkXHVkZDBiXHUyMWJiMCBCIHwgXHUyMzFhIDMyIERBWSAiLCAic2N5IjogImF1dG8iLCAidGxzIjogIm5vbmUiLCAidHlwZSI6ICIiLCAidiI6ICIyIn0=",
        "vless://be4fa3fe-2eef-4bdc-a6f7-a366ba055a3b@digikala.shahedyazd.ir:8080?security=none&type=ws&headerType=&path=%2Fincredible-offers&host=digikala.com#%E2%80%A2%20%20%F0%9F%87%A9%F0%9F%87%AA%20%E2%AD%90%20%F0%9D%97%A9%F0%9D%97%9C%F0%9D%97%A3",
        "vless://be4fa3fe-2eef-4bdc-a6f7-a366ba055a3b@zip.plantgreen.ir:8443?security=reality&type=tcp&headerType=&path=&host=&sni=tgju.org&fp=firefox&pbk=eUzR83jhnC_Mq_tOuIHKW4sPa_D2jjYSeyrunYS-Zm4&sid=33c48970a3f211ed#%E2%80%A2%20%F0%9F%87%A9%F0%9F%87%AA%20%F0%9D%97%97%F0%9D%97%98%20%D8%A7%DB%8C%D8%B1%D8%A7%D9%86%D8%B3%D9%84%20",
        "vless://be4fa3fe-2eef-4bdc-a6f7-a366ba055a3b@crm.xpersian.com:8443?security=reality&type=tcp&headerType=&path=&host=&sni=tgju.org&fp=firefox&pbk=eUzR83jhnC_Mq_tOuIHKW4sPa_D2jjYSeyrunYS-Zm4&sid=33c48970a3f211ed#%E2%80%A2%20%F0%9F%87%A9%F0%9F%87%AA%20%F0%9D%97%97%F0%9D%97%98%20%D9%87%D9%85%D8%B1%D8%A7%D9%87%20%D8%A7%D9%88%D9%84",
        "vless://be4fa3fe-2eef-4bdc-a6f7-a366ba055a3b@www.shahedyazd.ir:8443?security=reality&type=tcp&headerType=&path=&host=&sni=tgju.org&fp=chrome&pbk=eUzR83jhnC_Mq_tOuIHKW4sPa_D2jjYSeyrunYS-Zm4&sid=33c48970a3f211ed#%E2%80%A2%20%F0%9F%87%BA%F0%9F%87%B2%20%E2%AD%90%20%F0%9D%97%A9%F0%9D%97%9C%F0%9D%97%A3%20%D9%87%D9%85%D8%B1%D8%A7%D9%87%20%D8%A7%D9%88%D9%84%20",
        "vless://be4fa3fe-2eef-4bdc-a6f7-a366ba055a3b@tun.plantgreen.ir:80?security=none&type=tcp&headerType=http&path=%2F&host=varzesh3.com#%E2%80%A2%20%F0%9F%87%A9%F0%9F%87%AA%20%F0%9D%97%97%F0%9D%97%98%20%D8%B2%D8%A7%D9%BE%D8%A7%D8%B3",
        "vless://be4fa3fe-2eef-4bdc-a6f7-a366ba055a3b@tun.plantgreen.ir:80?security=none&type=tcp&headerType=http&path=%2F&host=varzesh3.com#%D9%84%D8%B7%D9%81%D8%A7%20%D9%87%D8%B1%20%D8%B3%D8%A7%D8%B9%D8%AA%20%DB%8C%DA%A9%20%D8%A8%D8%A7%D8%B1%20%D8%A7%D8%B4%D8%AA%D8%B1%D8%A7%DA%A9%20%D8%B1%D9%88%20%D8%A2%D9%BE%D8%AF%DB%8C%D8%AA%20%DA%A9%D9%86%DB%8C%D8%AF%E2%84%B9%EF%B8%8F"
    ],
    "subscription_url": "https://www.ikco.org/sub/bW1kLXRlc3RfYWpza2Rua2phc25kYXNkYSwxNzUxMzU0MTQxLNHJ1uSibj",
    "excluded_inbounds": {
        "vmess": [],
        "vless": []
    },
    "admin": {
        "username": "iranvpn",
        "is_sudo": true,
        "telegram_id": null,
        "discord_webhook": null,
        "users_usage": 1274793737729719
    }
}

"""