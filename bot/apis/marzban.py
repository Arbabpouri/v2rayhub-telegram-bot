# region imports

import httpx
from typing import Optional, List
from settings.config import MARZBAN_BASE_API_URL, MARZBAN_USERNAME, MARZBAN_PASSWORD, ConfigVariableChangable
from schemas import marzban_schemas

# endregion

class MarzbanResetStrategy:
    NO_RESET_STRATEGY = "no_reset"
    DAY_RESET_STRATEGY = "day"
    WEEK_RESET_STRATEGY = "week"
    MONTH_RESET_STRATEGY = "month"
    YEAR_RESET_STRATEGY = "year"


class MarzbanClient:
    
    def __init__(self):
        
        self.__headers = {
            "Content-Type": "application/json",
            "Authorization": ConfigVariableChangable.MARZBAN_API_TOKEN
        }
        self.__get_token = {
            "Content-Type": "application/json",
            "Content-Type": "application/x-www-form-urlencoded"
        }
        self.__user_url = f"{MARZBAN_BASE_API_URL}/user/"
        self.__admin_url = f"{MARZBAN_BASE_API_URL}/admin/"
        
    async def get_token(self, marzban_sername: Optional[str] = MARZBAN_USERNAME, marzban_password: Optional[str] = MARZBAN_PASSWORD) -> bool:
        try:
            
            data = marzban_schemas.TokenCreate(
                username=marzban_sername,
                password=marzban_password
            )
            
            async with httpx.AsyncClient(follow_redirects=True, verify=False) as httpx_client:
                
                create_token_response = await httpx_client.post(
                    url=self.__admin_url + "token",
                    data=data.model_dump(),
                    headers=self.__get_token
                )
                
                if create_token_response.status_code != 200:
                    return False
                
                response_schemas = marzban_schemas.TokenRead(**create_token_response.json())
                ConfigVariableChangable.MARZBAN_API_TOKEN = f"{response_schemas.token_type} {response_schemas.access_token}"
                         
                return True
        
        except Exception as e:
            print("error :", e)
            return False
    
    async def create_user(
        self,
        username: str, 
        data_volume: int,
        expire_time: int,
        note: Optional[str] = "mmd-v2rayhub-telegram-bot",
        data_limit_reset_strategy: Optional[str] = MarzbanResetStrategy.NO_RESET_STRATEGY,
        vless_inbounds: List[str] = ["VLESS WS Header NoTLS", "VLESS TCP REALITY", "VLESS TCP Header NoTLS info"],
        vmess_inbounds: List[str] = ["VMESS TCP NOTLS info"],
    ) -> marzban_schemas.UserRead | None:
        
        try:
            
            if data_volume == 0:
                data_volume = 5 * 1024 * 1024 * 1024
                data_limit_reset_strategy = MarzbanResetStrategy.DAY_RESET_STRATEGY
            
            data = marzban_schemas.UserCreate(
                username=username,
                note=note,
                data_limit=data_volume,
                expire=expire_time,
                data_limit_reset_strategy=data_limit_reset_strategy,
                proxy_settings=marzban_schemas.ProxySettings(
                    vmess=marzban_schemas.VmessSettings(), 
                    vless=marzban_schemas.VlessSettings(),
                    trojan=marzban_schemas.TrojanSettings(), 
                    shadowsocks=marzban_schemas.ShadowsocksSettings(),
                ),
                inbounds=marzban_schemas.Inbounds(vless=vless_inbounds, vmess=vmess_inbounds)
            )
                    
            async with httpx.AsyncClient(follow_redirects=True, verify=False) as httpx_client:
                
                create_user_response = await httpx_client.post(
                    url=self.__user_url,
                    data=data.model_dump_json(indent=4),
                    headers=self.__headers,
                )
                                
                if create_user_response.status_code == 401:
                    if not await self.get_token():
                        return None
                    return self.create_user(
                        username=username,
                        data_volume=data_volume,
                        expire_time=expire_time,
                        note=note,
                        data_limit_reset_strategy=data_limit_reset_strategy, 
                        vless_inbounds=vless_inbounds,
                        vmess_inbounds=vmess_inbounds
                    )
                elif create_user_response.status_code != 201:
                    return None
                
                response_schemas = marzban_schemas.UserRead(**create_user_response.json()) 

                return response_schemas
        
        except Exception as e:
            print(e)
                    
    async def get_user(self, username: str) -> marzban_schemas.UserRead | None:
        
        try:
            
            async with httpx.AsyncClient(follow_redirects=True, verify=False) as httpx_client:
                
                get_user_response = await httpx_client.get(
                    url=self.__user_url + username,
                    headers=self.__headers,
                )
                
                if get_user_response.status_code == 401:
                    if not await self.get_token():
                        return None
                    return self.get_user(username=username)
                elif get_user_response.status_code != 200:
                    return None
                
                response_schemas = marzban_schemas.UserRead(**get_user_response.json())
                return response_schemas
        
        except Exception as e:
            print(e)
            return None
    
    async def modify_user(
        self,
        username: str, 
        data_volume: int,
        expire_time: int,
        note: Optional[str] = "mmd-v2rayhub-telegram-bot",
        data_limit_reset_strategy: Optional[str] = MarzbanResetStrategy.NO_RESET_STRATEGY,
        vless_inbounds: List[str] = ["VLESS WS Header NoTLS", "VLESS TCP REALITY", "VLESS TCP Header NoTLS info"],
        vmess_inbounds: List[str] = ["VMESS TCP NOTLS info"],
    ) -> marzban_schemas.UserRead | None:
        
        try:
            
            if data_volume == 0:
                data_volume = 5 * 1024 * 1024 * 1024
                data_limit_reset_strategy = MarzbanResetStrategy.DAY_RESET_STRATEGY

            user_geted = await self.get_user(username=username)
            
            if not user_geted:
                return None
            
            data = marzban_schemas.UserCreate(
                username=username,
                note=note,
                data_limit=data_volume,
                expire=expire_time,
                data_limit_reset_strategy=data_limit_reset_strategy,
                proxy_settings=marzban_schemas.ProxySettings(
                    vmess=marzban_schemas.VmessSettings(), 
                    vless=marzban_schemas.VlessSettings(),
                    trojan=marzban_schemas.TrojanSettings(), 
                    shadowsocks=marzban_schemas.ShadowsocksSettings(),
                ),
                inbounds=marzban_schemas.Inbounds(vless=vless_inbounds, vmess=vmess_inbounds)
            )
        
            async with httpx.AsyncClient(follow_redirects=True, verify=False) as httpx_client:
                
                modify_user_response = await httpx_client.post(
                    url=self.__user_url + username,
                    data=data.model_dump_json(indent=4),
                    headers=self.__headers,
                )
                
                if modify_user_response.status_code == 401:
                    if not await self.get_token():
                        return None
                    return self.create_user(
                        username=username,
                        data_volume=data_volume,
                        expire_time=expire_time,
                        note=note,
                        data_limit_reset_strategy=data_limit_reset_strategy, 
                        vless_inbounds=vless_inbounds,
                        vmess_inbounds=vmess_inbounds
                    )
                elif modify_user_response.status_code != 200:
                    return None
                
                response_schemas = marzban_schemas.UserRead(**modify_user_response.json())
                
                print(response_schemas)
                
                return response_schemas
        
        except Exception as e:
            print(e)
    
    async def delete_user(self, username: str) -> bool | None:
        
        try:
            
            async with httpx.AsyncClient(follow_redirects=True, verify=False) as httpx_client:
                
                get_user_response = await httpx_client.delete(
                    url=self.__user_url + username,
                    headers=self.__headers,
                )
                
                if get_user_response.status_code == 404:
                    return True
                elif get_user_response.status_code == 401:
                    if not await self.get_token():
                        return None
                    return self.delete_user(username=username)
                elif get_user_response.status_code != 204:
                    return False
                
                return True

        
        except Exception as e:
            print(e)
            return False
    
    async def change_sub_url(self, username: str) -> marzban_schemas.UserRead | None:
        try:
            
            async with httpx.AsyncClient(follow_redirects=True, verify=False) as httpx_client:
                
                change_sub_url_response = await httpx_client.post(
                    url=f"{self.__user_url}{username}/revoke_sub",
                    headers=self.__headers,
                )
                                
                if change_sub_url_response.status_code == 401:
                    if not await self.get_token():
                        return None
                    return self.change_sub_url(username=username)
                elif change_sub_url_response.status_code != 200:
                    return None
                
                response_schemas = marzban_schemas.UserRead(**change_sub_url_response.json())
                return response_schemas
        
        except Exception as e:
            print(e)
            return None
    