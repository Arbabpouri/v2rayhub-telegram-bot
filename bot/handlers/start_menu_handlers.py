# region imports

import shortuuid
from telethon.events import CallbackQuery, NewMessage, StopPropagation
from telethon.custom import Message
from datetime import datetime, timedelta
from buttons.inline_buttons import InlineButtons, InlineButtonsData
from buttons.text_buttons import TextButtons, TextButtonsString
from buttons.url_buttons import UrlButtons
from apis.marzban import MarzbanClient
from functions.qrcode_functions import make_qrcode
from functions.filters_functions import filter_user_move
from functions.step_functions import set_step, delete_step, Parts
from settings.strings import (
    CONTACT_US,
    SELECT,
    DEACTIVE, 
    SELECT_PLAN, 
    PLAN_NOT_FOUND,
    TEST_DEADLINE_NOT_END,
    ERROR,
    WAIT,
    SELECT_SERVICE,
    SERVICE_NOT_FOUND,
    my_account_info,
    referral_reply,
    referral_banner,
    show_v2ray_service,
    StringsVariableChangable,
)
from settings.config import REFERRAL_IMAGE_ADDRESS, ConfigVariableChangable
from settings.client import client
from settings.database import SessionLocal, UserModel, V2rayPlansModel, V2rayServiceModel

# endregion


# region CallBackQuery Handlers

# CallBackQuery Handler, send support username
@client.on(event=CallbackQuery(data=InlineButtonsData.MESSAGE_TO_SUPPORT_CONFIRM_RULES, func=filter_user_move))
async def send_support_username(event: CallbackQuery.Event) -> None:
    
    try:
        
        await event.edit(CONTACT_US, buttons=UrlButtons.CONTACT_US)
    
    finally:
        raise StopPropagation


# endregion


# region NewMessage Handlers

# NewMessage handler, test v2ray
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.TEST_SERVICE})", func=filter_user_move))
async def test_service(event: Message) -> None:
    
    try:
        
        wait_message = None
        set_step(event.sender_id, Parts.GET_TEST_V2RAY)
        
        if not ConfigVariableChangable.ACTIVE_DEACTIVE_TEST_V2RAY:
            await event.reply(DEACTIVE, buttons=TextButtons.START_MENU)
            raise StopPropagation
        
        time_now = datetime.now()
        
        with SessionLocal() as session:
            
            user_test_service = session.query(V2rayServiceModel).filter(
                V2rayServiceModel.user_id == event.sender_id, 
                V2rayServiceModel.is_test_service == True,
                V2rayServiceModel.service_created_time > time_now - timedelta(ConfigVariableChangable.TEST_V2RAY_LIMIT)
            ).first()
            
            if user_test_service:
                await event.reply(TEST_DEADLINE_NOT_END, buttons=TextButtons.START_MENU)
                raise StopPropagation
        
            wait_message = await event.reply(WAIT)

            marzban = MarzbanClient()
            
            service = V2rayServiceModel(
                service_id=shortuuid.uuid(),
                service_name=str(event.sender_id),
                service_volume=ConfigVariableChangable.TEST_V2RAY_VOLUME,
                service_user_limit=1,
                is_test_service=True,
                service_created_time=time_now,
                service_expire_time=time_now + timedelta(ConfigVariableChangable.TEST_V2RAY_DEADLINE),
                service_price=0.0,
                user_id=event.sender_id
            )
            
            vmess_inbounds = []
            vless_inbounds = []
            
            if ConfigVariableChangable.TEST_V2RAY_INBOUND.lower().startswith('vmess'):
                vmess_inbounds.append(ConfigVariableChangable.TEST_V2RAY_INBOUND)
            else:
                vless_inbounds.append(ConfigVariableChangable.TEST_V2RAY_INBOUND)
            
            create_service = await marzban.create_user(
                username=service.service_username,
                data_volume=service.service_volume * 1024 * 1024 * 1024, # GB to Byte
                expire_timestap=int(service.service_expire_time.timestamp()),
                vless_inbounds=vless_inbounds,
                vmess_inbounds=vmess_inbounds
            )
            
            if not create_service:
                await event.reply(ERROR, buttons=TextButtons.START_MENU)
                raise StopPropagation
            
            service.service_sub_url = create_service.subscription_url
            qrcode = await make_qrcode(create_service.subscription_url)
            service.qrcode_sub = qrcode.getvalue()
            qrcode.seek(0)
            session.add(service)
                        
            if service.qrcode_sub:
                await client.send_file(
                    entity=event.chat_id,
                    file=qrcode,
                    caption=show_v2ray_service(service, create_service.used_traffic // 1024 // 1024, create_service.status),
                    buttons=TextButtons.START_MENU
                )
            else:
                await client.send_message(
                    entity=event.chat_id,
                    message=show_v2ray_service(service, create_service.used_traffic // 1024 // 1024, create_service.status),
                    buttons=TextButtons.START_MENU
                )
            
            session.commit()
        
    except Exception as e:
        print(e)
            
    finally:
        
        if wait_message:
            await wait_message.delete()
        
        delete_step(event.sender_id)
        
        raise StopPropagation
    

# NewMessage handler, buy service
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.BUY_V2RAY_SERVICE})", func=filter_user_move))
async def buy_service(event: Message) -> None:
    
    try:
        
        if not ConfigVariableChangable.ACTIVE_DEACTIVE_SELL_SERVICE:
            await event.reply(DEACTIVE, buttons=TextButtons.START_MENU)
            raise StopPropagation
        
        with SessionLocal() as session:
            plans = session.query(V2rayPlansModel).all()
            if not plans:
                await event.reply(PLAN_NOT_FOUND, buttons=TextButtons.START_MENU)
            else:
                await event.reply(SELECT_PLAN, buttons=InlineButtons.show_v2ray_plans(plans=plans))
    
    finally:
        raise StopPropagation


# NewMessage handler, send services
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.MY_SERVICES})", func=filter_user_move))
async def my_services(event: Message) -> None:
    
    try:
        
        with SessionLocal() as session:
            
            services = session.query(V2rayServiceModel).filter_by(service_is_deleted=False).all()
            
            if not services:
                await event.reply(SERVICE_NOT_FOUND, buttons=TextButtons.START_MENU)
                raise StopPropagation
            
            await event.reply(SELECT_SERVICE, buttons=InlineButtons.show_services(services=services))    
        
    except Exception as e:
        print(e)
        await event.reply(ERROR, buttons=TextButtons.START_MENU)
    
    finally:
        raise StopPropagation


# NewMessage handler, send account info
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.MY_ACCOUNT})", func=filter_user_move))
async def my_account(event: Message) -> None:
    
    try:
        
        with SessionLocal() as session:
            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            await event.reply(my_account_info(user=user), buttons=TextButtons.START_MENU)
        
    finally:
        raise StopPropagation


# NewMessage handler, send rules
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.RULES})", func=filter_user_move))
async def rules(event: Message) -> None:
    
    try:
        
        await event.reply(StringsVariableChangable.RULES, buttons=TextButtons.START_MENU)
    
    finally:
        raise StopPropagation
    
    
# NewMessage handler, send help text
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.HELP})", func=filter_user_move))
async def help(event: Message) -> None:
    
    try:
        await event.reply(StringsVariableChangable.HELP, buttons=await UrlButtons.support_channel(ConfigVariableChangable.SUPPORT_CHANNEL_URL))
    
    finally:
        raise StopPropagation
    

# NewMessage handler, send support 
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.CONTACT_US})", func=filter_user_move))
async def contact_us(event: Message) -> None:
    
    try:
        await event.reply(StringsVariableChangable.MESSAGE_TO_SUPPORT_TEXT, buttons=InlineButtons.MESSAGE_TO_SUPPORT)
    
    finally:
        raise StopPropagation
    
    
# NewMessage handler, send deposit panel
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.DEPOSIT_PANEL})", func=filter_user_move))
async def deposit(event: Message) -> None:
    
    try:
    
        await event.reply(SELECT, buttons=TextButtons.DEPOSIT_PLAN)
    
    finally:
        raise StopPropagation
    
    
# NewMessage handler, send referral banner
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.REFERRAL})", func=filter_user_move))
async def referral(event: Message) -> None:
    
    try:
    
        with SessionLocal() as session:
            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            message = await client.send_file(entity=event.chat_id, file=REFERRAL_IMAGE_ADDRESS, caption=referral_banner(event.sender_id))
            await client.send_message(entity=event.chat_id, message=referral_reply(user), buttons=TextButtons.DEPOSIT_PLAN, reply_to=message)
    except Exception as e:
        print(e)

    finally:
        raise StopPropagation

# endregion
