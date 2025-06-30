# region imports

import asyncio
from telethon.types import PeerUser
from telethon.errors import FloodWaitError
from aiocron import crontab
from datetime import datetime, timedelta
from settings.client import client
from settings.database import SessionLocal, V2rayServiceModel
from settings.strings import (
    expired_deadline_notif,
    expired_deadline_notif_after,
    expired_deadline_notif_before,
)
# endregion


# region crons


@crontab("5 * * * *")
async def service_check_deadline_cron() -> None:
    
    try:
        
        with SessionLocal() as session:
            
            try:
            
                cases = [
                    {
                        "day_offset": -1,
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
                        "day_offset": 1,
                        "notification_num": 2,
                        "should_delete": False,
                        "text_func": expired_deadline_notif_after,
                    },
                    {
                        "day_offset": 3,
                        "notification_num": 3,
                        "should_delete": False,
                        "text_func": expired_deadline_notif_after,
                    },
                    {
                        "day_offset": 5,
                        "notification_num": 4,
                        "should_delete": True,
                        "text_func": expired_deadline_notif_after,
                    },
                ]

                services = session.query(V2rayServiceModel)
                today_start = datetime.now()
                today_end = datetime(today_start.year, today_start.month, today_start.day, 23, 59, 59)

                for case in cases:
                    
                    start = today_start + timedelta(days=case["day_offset"])
                    end = today_end + timedelta(days=case["day_offset"])

                    results = services.filter(
                        V2rayServiceModel.service_expire_time.between(start, end),
                        V2rayServiceModel.expired_notification_number == case["notification_num"],
                        V2rayServiceModel.service_is_deleted == False,
                    ).all()

                    for service in results:
                        
                        try:
                            
                            await client.send_message(
                                entity=PeerUser(service.user_id),
                                message=case["text_func"](service.service_id, case["day_offset"]),
                            )
                            
                            service.expired_notification_number += 1
                            service.service_is_deleted = True
                                
                        except FloodWaitError as e:
                            
                            await asyncio.sleep(e.seconds)
                        
                        except: pass

                session.commit()
                await asyncio.sleep(0.05)

                        
            finally:
                
                session.commit()
    
    except Exception as e:
        print(e)


@crontab("")
async def service_check_volume_cron() -> None:
    
    try:
        pass
    
    
    except Exception as e:
        print(e)

# endregion