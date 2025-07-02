# region imports

import shortuuid
from datetime import datetime, timedelta
from telethon.events import CallbackQuery, NewMessage, StopPropagation
from apis.marzban import MarzbanClient
from buttons.inline_buttons import InlineButtonsData, InlineButtons, BackToEnum
from buttons.text_buttons import TextButtons, TextButtonsString
from settings.client import client
from settings.database import SessionLocal, UserModel, V2rayPlansModel, V2rayServiceModel
from settings.strings import SELECT, PLAN_NOT_FOUND, LOW_BALANCE, created_v2ray_service, show_plans
from functions.qrcode_functions import make_qrcode
from functions.filters_functions import (
    filter_user_move,
    filter_admin_move,
    filter_buy_v2ray_plan,
    filter_acc_buy_v2ray_plan
)

# endregion

# region CallbackQuery Handlers

# CallbackQuery Handler, select plan for buy
@client.on(event=CallbackQuery(func=filter_buy_v2ray_plan))
async def buy_v2ray_plan(event: CallbackQuery.Event) -> None:
    
    try:
        
        plan_id = str(event.data.decode()).replace(InlineButtonsData.BUY_V2RAY_SERVICE.decode(), '')
        
        if not plan_id.isnumeric():
            raise StopPropagation
        
        plan_id = int(plan_id)
            
        with SessionLocal() as session:
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(PLAN_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.BUY_PLANS))
                raise StopPropagation
            
            await event.edit(show_plans(plan), buttons=InlineButtons.buy_plan_buttons(plan_id=plan.id))
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, select plan for acc buy
@client.on(event=CallbackQuery(func=filter_acc_buy_v2ray_plan))
async def acc_buy_v2ray_plan(event: CallbackQuery.Event) -> None:
    
    try:
        
        plan_id = str(event.data.decode()).replace(InlineButtonsData.ACC_BUY_V2RAY_SERVICE.decode(), '')
        
        if not plan_id.isnumeric():
            raise StopPropagation
        
        plan_id = int(plan_id)
            
        with SessionLocal() as session:
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(PLAN_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.BUY_PLANS))
                raise StopPropagation

            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            
            if user.balance < plan.plan_price:
                
                await event.delete()
                await event.respond(LOW_BALANCE, buttons=TextButtons.DEPOSIT_PLAN)
                raise StopPropagation
            
            time_now = datetime.now()
            
            marzban = MarzbanClient()
            
            service = V2rayServiceModel(
                service_id=shortuuid.uuid(),
                service_name=str(event.sender_id),
                service_volume=plan.plan_volume,
                service_user_limit=plan.plan_user_limit,
                service_created_time=time_now,
                service_expire_time=time_now + timedelta(plan.plan_deadline),
                service_price=plan.plan_price,
                
            )
            
            create_service = await marzban.create_user(
                username=service.service_username,
                data_volume=service.service_volume * 1024 * 1024 * 1024, # GB to Byte
                expire_timestap=int(service.service_expire_time.timestamp()),
                # data_limit_reset_strategy="no-reset",
            )
            
            if not create_service:
                await event.edit('error', buttons=InlineButtons.back_to(BackToEnum.BUY_PLANS))
                raise StopPropagation
            
            service.service_sub_url = create_service.subscription_url
            service.qrcode_sub = await make_qrcode(create_service.subscription_url)
            session.add(service)
            
            await event.delete()
            
            if service.qrcode_sub:
                await client.send_file(
                    entity=event.chat_id,
                    file=service.qrcode_sub,
                    caption=created_v2ray_service(service),
                    buttons=TextButtons.START_MENU
                )
            else:
                await client.send_message(
                    entity=event.chat_id,
                    message=created_v2ray_service(service),
                    buttons=TextButtons.START_MENU
                )
            
            session.commit()
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# endregion



# region NewMessage Handlers


# endregion
