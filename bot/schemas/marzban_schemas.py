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
    data_limit: Optional[int] = None
    expire: int
    data_limit_reset_strategy: str = "no_reset"
    inbounds: Inbounds


# ──────── REQUEST ────────

class UserCreate(UserBase):
    pass

class TokenCreate(BaseModel):
    username: str
    password: str
    grant_type: Optional[str] = "password"
    scope: Optional[str] = ""
    client_id: Optional[str] = ""
    client_secret: Optional[str] = ""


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

    
class TokenRead(BaseModel):
    access_token: str
    token_type: str

