# region imports

import httpx
from typing import Optional, List
from settings.config import MARZBAN_API_TOKEN, MARZBAN_BASE_API_URL
from schemas import marzban_schemas

# endregion

class MarzbanClient:
    
    def __init__(self):
        
        self.__headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {MARZBAN_API_TOKEN}",
        }
        self.__user_url = f"{MARZBAN_BASE_API_URL}/user/"
    
    async def create_user(
        self,
        username: str, 
        data_volume: int,
        expire_timestap: int,
        note: Optional[str] = "mmd-v2rayhub-telegram-bot",
        data_limit_reset_strategy: Optional[str] = "no_reset",
        vless_inbounds: List[str] = ["VLESS WS Header NoTLS", "VLESS TCP REALITY", "VLESS TCP Header NoTLS info"],
        vmess_inbounds: List[str] = ["VMESS TCP NOTLS info"],
    ) -> marzban_schemas.UserRead | None:
        
        try:
            
            data = marzban_schemas.UserCreate(
                username=username,
                note=note,
                data_limit=data_volume,
                expire=expire_timestap,
                data_limit_reset_strategy=data_limit_reset_strategy,
                proxies=marzban_schemas.Proxies(vmess=marzban_schemas.ProxyAttr(), vless=marzban_schemas.ProxyAttr()),
                inbounds=marzban_schemas.Inbounds(vless=vless_inbounds, vmess=vmess_inbounds)
            )
        
            async with httpx.AsyncClient() as httpx_client:
                
                create_user_response = await httpx_client.post(
                    url=self.__user_url,
                    data=data.model_dump_json(indent=4),
                    headers=self.__headers,
                )
                
                if create_user_response.status_code != 200:
                    return None
                
                response_schemas = marzban_schemas.UserRead(**create_user_response.json())
                
                print(response_schemas)
                
                return response_schemas
        
        except Exception as e:
            print(e)
                    
    async def get_user(self, username: str) -> marzban_schemas.UserRead | None:
        
        try:
            
            async with httpx.AsyncClient() as httpx_client:
                
                get_user_response = await httpx_client.get(
                    url=self.__user_url + username,
                    headers=self.__headers,
                )
                
                if get_user_response.status_code != 200:
                    return None
                
                response_schemas = marzban_schemas.UserRead(**get_user_response.json())
                print(response_schemas)
                
                return response_schemas
        
        
        except Exception as e:
            print(e)
            return None
    
    async def modify_user(
        self,
        username: str, 
        data_volume: int,
        expire_timestap: int,
        note: Optional[str] = "mmd-v2rayhub-telegram-bot",
        data_limit_reset_strategy: Optional[str] = "no_reset",
        vless_inbounds: List[str] = ["VLESS WS Header NoTLS", "VLESS TCP REALITY", "VLESS TCP Header NoTLS info"],
        vmess_inbounds: List[str] = ["VMESS TCP NOTLS info"],
    ) -> marzban_schemas.UserRead | None:
        
        try:
            
            user_geted = await self.get_user(username=username)
            
            if not user_geted:
                return None
            
            data = marzban_schemas.UserCreate(
                username=user_geted.username,
                note=note,
                data_limit=user_geted.data_limit + data_volume,
                expire=user_geted.expire + expire_timestap,
                data_limit_reset_strategy=data_limit_reset_strategy,
                proxies=marzban_schemas.Proxies(vmess=marzban_schemas.ProxyAttr(), vless=marzban_schemas.ProxyAttr()),
                inbounds=marzban_schemas.Inbounds(vless=vless_inbounds, vmess=vmess_inbounds)
            )
        
            async with httpx.AsyncClient() as httpx_client:
                
                modify_user_response = await httpx_client.post(
                    url=self.__user_url + username,
                    data=data.model_dump_json(indent=4),
                    headers=self.__headers,
                )
                
                if modify_user_response.status_code != 200:
                    return None
                
                response_schemas = marzban_schemas.UserRead(**modify_user_response.json())
                
                print(response_schemas)
                
                return response_schemas
        
        except Exception as e:
            print(e)
    
    async def delete_user(self, username: str) -> bool | None:
        
        try:
            
            
            async with httpx.AsyncClient() as httpx_client:
                
                get_user_response = await httpx_client.delete(
                    url=self.__user_url + username,
                    headers=self.__headers,
                )
                
                if get_user_response.status_code == 404:
                    return None
                
                elif get_user_response != 200:
                    return False
                
                return True

        
        except Exception as e:
            print(e)
            return False
        