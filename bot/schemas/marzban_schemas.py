from pydantic import BaseModel
from typing import Optional, List, Union
from uuid import UUID, uuid4
from datetime import datetime


# ───── Proxy Models ─────

class VmessSettings(BaseModel):
    id: Optional[Union[str, UUID]] = str(uuid4())
    flow: Optional[str] = ""


class VlessSettings(BaseModel):
    id: Optional[Union[str, UUID]] = str(uuid4())
    flow: Optional[str] = ""


class TrojanSettings(BaseModel):
    password: Optional[str] = str(uuid4())


class ShadowsocksSettings(BaseModel):
    password: Optional[str] = str(uuid4())
    method: Optional[str] = "chacha20-ietf-poly1305"


# ───── Proxy Settings ─────

class ProxySettings(BaseModel):
    vmess: VmessSettings
    vless: VlessSettings
    trojan: TrojanSettings
    shadowsocks: ShadowsocksSettings


# ───── Next Plan ─────

class NextPlan(BaseModel):
    user_template_id: Optional[int] = 0
    data_limit: Optional[int] = 0
    expire: Optional[int] = 0
    add_remaining_traffic: Optional[bool] = False


# ───── Admin Model ─────

class Admin(BaseModel):
    username: str
    is_sudo: Optional[bool] = False
    telegram_id: Optional[Union[str, int]] = None
    discord_webhook: Optional[Union[str, int]] = None
    users_usage: Optional[int] = None


# ───── Base User Model ─────

class Inbounds(BaseModel):
    vless: List[str] = []
    vmess: List[str] = []

class UserBase(BaseModel):
    proxy_settings: ProxySettings
    expire: Optional[datetime] = None
    data_limit: Optional[int] = None
    data_limit_reset_strategy: str = "no_reset"
    note: Optional[str] = None
    status: str = "active"
    username: str
    on_hold_expire_duration: Optional[int] = None
    on_hold_timeout: Optional[datetime] = None
    group_ids: Optional[List[int]] = [2]
    auto_delete_in_days: Optional[int] = None
    # next_plan: Optional[NextPlan] = NextPlan()
    inbounds: Optional[Inbounds] = None


# ───── User Create Request ─────

class UserCreate(UserBase):
    pass


# ───── User Read Response ─────

class UserRead(UserBase):
    id: int
    used_traffic: int
    lifetime_used_traffic: int
    created_at: datetime
    sub_updated_at: Optional[datetime] = None
    sub_last_user_agent: Optional[str] = None
    online_at: Optional[datetime] = None
    subscription_url: Optional[str] = ""
    admin: Admin


# ───── Token Models ─────

class TokenCreate(BaseModel):
    username: str
    password: str
    grant_type: Optional[str] = "password"
    scope: Optional[str] = ""
    client_id: Optional[str] = ""
    client_secret: Optional[str] = ""


class TokenRead(BaseModel):
    access_token: str
    token_type: str


# region Marzban Old Version Schemas

# from pydantic import BaseModel
# from typing import Optional, List, Any, Union
# from uuid import uuid4, UUID


# ──────── COMMON MODELS ────────

# class ProxyAttr(BaseModel):
#     id: Optional[Union[bytes, str, UUID]] = uuid4()
#     flow: Optional[str] = ""

# class Proxies(BaseModel):
#     vmess: ProxyAttr
#     vless: ProxyAttr

# class Inbounds(BaseModel):
#     vless: List[str] = []
#     vmess: List[str] = []

# class Admin(BaseModel):
#     username: str
#     is_sudo: bool
#     telegram_id: Optional[Union[str, int]] = None
#     discord_webhook: Optional[Union[str, int]] = None
#     users_usage: int


# # ──────── BASE USER ────────

# class UserBase(BaseModel):
#     status: Optional[str] = 'active'
#     username: str
#     note: Optional[str] = "mmd-v2rayhub-telegram-bot"
#     proxies: Proxies
#     data_limit: Optional[int] = None
#     expire: int
#     data_limit_reset_strategy: str = "no_reset"
#     inbounds: Inbounds


# # ──────── REQUEST ────────

# class UserCreate(UserBase):
#     pass

# class TokenCreate(BaseModel):
#     username: str
#     password: str
#     grant_type: Optional[str] = "password"
#     scope: Optional[str] = ""
#     client_id: Optional[str] = ""
#     client_secret: Optional[str] = ""


# # ──────── RESPONSE ────────

# class UserRead(UserBase):
#     sub_updated_at: Optional[Any] = None
#     sub_last_user_agent: Optional[Any] = None
#     online_at: Optional[Any] = None
#     on_hold_expire_duration: Optional[Any] = None
#     on_hold_timeout: Optional[Any] = None
#     auto_delete_in_days: Optional[Any] = None
#     next_plan: Optional[Any] = None
#     used_traffic: int
#     lifetime_used_traffic: int
#     created_at: str
#     links: List[str] = []
#     subscription_url: str
#     excluded_inbounds: Inbounds
#     admin: Admin

    
# class TokenRead(BaseModel):
#     access_token: str
#     token_type: str


# endregion
