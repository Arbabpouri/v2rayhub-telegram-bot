# region imports

import asyncio
import aiocron
from telethon.types import PeerUser
from telethon.errors import FloodWaitError
from datetime import datetime, timedelta
from apis.marzban import MarzbanClient
from settings.client import client
from settings.database import SessionLocal, V2rayServiceModel
from settings.strings import (
    expired_deadline_notif,
    expired_deadline_notif_after,
    expired_deadline_notif_before,
    used_x_percent_volume,
)
# endregion


# region crons

@aiocron.crontab("* * * * *")
async def service_check_deadline_cron() -> None:
    
    try:
        
        with SessionLocal() as session:
            
            try:
            
                cases = [
                    {
                        "day_offset": 1,
                        "notification_num": 0,
                        "should_delete": False,
                        "text_func": expired_deadline_notif_before,
                    },
                    {
                        "day_offset": 0,
                        "notification_num": 1,
                        "should_delete": False,
                        "text_func": expired_deadline_notif,
                    },
                    {
                        "day_offset": -1,
                        "notification_num": 2,
                        "should_delete": False,
                        "text_func": expired_deadline_notif_after,
                    },
                    {
                        "day_offset": -3,
                        "notification_num": 3,
                        "should_delete": False,
                        "text_func": expired_deadline_notif_after,
                    },
                    {
                        "day_offset": -5,
                        "notification_num": 4,
                        "should_delete": True,
                        "text_func": expired_deadline_notif_after,
                    },
                ]

                services = session.query(V2rayServiceModel)
                today_start = datetime.now()

                for case in cases:
                    
                    start = today_start + timedelta(days=case["day_offset"])

                    results = services.filter(
                        V2rayServiceModel.service_expire_time <= start,
                        V2rayServiceModel.expired_notification_number <= case["notification_num"],
                        V2rayServiceModel.service_is_deleted == False,
                    ).all()

                    for service in results:
                        
                        try:
                            
                            if service.is_test_service:
                                
                                if case["day_offset"] >= 1:
                                    
                                    await client.send_message(PeerUser(service.user_id), case["text_func"](service.service_username, case["day_offset"]))
                                    service.expired_notification_number = case["notification_num"] + 1
                                
                                else:
                                    
                                    if await MarzbanClient().delete_user(username=service.service_username):
                                        await client.send_message(PeerUser(service.user_id), expired_deadline_notif(service.service_username))
                                        service.service_is_deleted = True
                                        service.expired_notification_number = case["notification_num"] + 1
                        
                            else:
                        
                                await client.send_message(PeerUser(service.user_id), case["text_func"](service.service_username, case["day_offset"]))
                                service.expired_notification_number = case["notification_num"] + 1
                        
                                if case["should_delete"] and await MarzbanClient().delete_user(username=service.service_username):
                                    service.service_is_deleted = True
                        
                        except FloodWaitError as e:
                            await asyncio.sleep(e.seconds)
                        except:
                            pass

                session.commit()
                await asyncio.sleep(0.05)

            finally:
                
                session.commit()
    
    except Exception as e:
        print(e)


@aiocron.crontab("* * * * *")
async def service_check_volume_cron() -> None:
    
    try:

        with SessionLocal() as  session:
            
            marzban_client = MarzbanClient()
            services = session.query(V2rayServiceModel).filter(
                V2rayServiceModel.service_is_deleted == False,
                V2rayServiceModel.service_volume != 0,
            ).all()
            
            for service in services:
                
                try:
                
                    get_user = await marzban_client.get_user(service.service_username)
                    
                    if not get_user:
                        continue
                    
                    serviec_volume = service.service_volume * 1024 # GB -> Mb
                    used_trafic =  get_user.used_traffic / 1024 / 1024 # byte -> Mb
                    used_data =  serviec_volume - used_trafic # Mb
                    
                    if used_data <= 50 and not service.end_volume_notification: # end
                        
                        await client.send_message(entity=PeerUser(service.user_id), message=used_x_percent_volume(service.service_username, 100))
                        service.end_volume_notification = True
                    
                    elif used_trafic * 78 / 100 <= used_data <= used_trafic * 85 / 100:  # if used_data between 78 % - 85 % used -> True
                        
                        await client.send_message(entity=PeerUser(service.user_id), message=used_x_percent_volume(service.service_username, 80))
                        service.used_80_percent_volume_notification = True
                
                except FloodWaitError as e:
                    await asyncio.sleep(e.seconds + 0.5)
                
                except Exception as e:
                    print("error in service_check_volume_cron :", e)
            
            session.commit()
    
    except Exception as e:
        print(e)

# endregion
