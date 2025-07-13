# region imports

import time
import shortuuid
from telethon.events import CallbackQuery, NewMessage, StopPropagation
from telethon.custom import Message
from datetime import datetime, timedelta
from buttons.inline_buttons import InlineButtons, InlineButtonsData
from buttons.text_buttons import TextButtons, TextButtonsString
from buttons.url_buttons import UrlButtons
from apis.marzban import MarzbanClient
from functions.qrcode_functions import make_qrcode
from functions.filters_functions import filter_user_move, filter_show_factors, filter_message_to_admin_sleep_time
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
    FACTOR_NOT_FOUND,
    SERVICE_NOT_FOUND,
    PLEASE_SHOW_QUESTIONS,
    my_account_info,
    show_v2ray_service,
    show_factors,
    StringsVariableChangable,
)
from settings.config import ConfigVariableChangable, SHOW_FACTORS_LIMIT
from settings.client import client
from settings.database import SessionLocal, UserModel, V2rayPlansModel, V2rayServiceModel, DepositModel

# endregion


# region CallBackQuery Handlers
    
# CallBackQuery Handler, send rules
@client.on(event=CallbackQuery(data=InlineButtonsData.RULES, func=filter_user_move))
async def send_rules(event: CallbackQuery.Event) -> None:
    
    try:
        
        await event.edit(StringsVariableChangable.RULES)
    
    finally:
        raise StopPropagation


# CallBackQuery Handler, send support username
@client.on(event=CallbackQuery(func=filter_message_to_admin_sleep_time))
async def send_support_username(event: CallbackQuery.Event) -> None:
    
    try:
        
        timestamp = int(str(event.data.decode()).replace(InlineButtonsData.I_UNDERSTAND_SUPPORT.decode(), ''))
        
        if time.time() - timestamp < 0:
            await event.answer(PLEASE_SHOW_QUESTIONS, alert=True)
            return
        
        await event.edit(CONTACT_US, buttons=UrlButtons.CONTACT_US)
    
    except Exception as e:
        print(e)
    
    finally:
        raise StopPropagation


# CallBackQuery Handler, send rules
@client.on(event=CallbackQuery(func=filter_show_factors))
async def show_factors_next_back(event: CallbackQuery.Event) -> None:
    
    try:
        
        number = int(str(event.data.decode()).replace(InlineButtonsData.SHOW_FACTORS.decode(), ''))
        
        with SessionLocal() as session:
            
            start = (number - 1) * SHOW_FACTORS_LIMIT
            end = start + SHOW_FACTORS_LIMIT
            
            factors = session.query(DepositModel).filter_by(user_id=event.sender_id).slice(start, end).all()
            factors_num = session.query(DepositModel).filter_by(user_id=event.sender_id).count()
            
            if not factors:
                await event.answer(FACTOR_NOT_FOUND, alert=True)
                return
                        
            await event.edit(
                show_factors(factors=factors, start_number=number),
                buttons=InlineButtons.show_factors_buttons(number=number, end=True if factors_num <= end else False)
            )
    
    except Exception as e:
        print(e)
    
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
            return
        
        time_now = datetime.now()
        
        with SessionLocal() as session:
            
            user_test_service = session.query(V2rayServiceModel).filter(
                V2rayServiceModel.user_id == event.sender_id, 
                V2rayServiceModel.is_test_service == True,
                V2rayServiceModel.service_created_time > time_now - timedelta(ConfigVariableChangable.TEST_V2RAY_LIMIT)
            ).first()
            
            if user_test_service:
                await event.reply(TEST_DEADLINE_NOT_END, buttons=TextButtons.START_MENU)
                return
        
            wait_message = await event.reply(WAIT)

            marzban = MarzbanClient()
            
            service_id = shortuuid.uuid()[:8]
            
            service = V2rayServiceModel(
                service_id=service_id,
                service_name=service_id,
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
                return
            
            service.service_sub_url = create_service.subscription_url
            qrcode = await make_qrcode(create_service.subscription_url)
            service.qrcode_sub = qrcode.getvalue()
            qrcode.seek(0)
            session.add(service)
                        
            if service.qrcode_sub:
                await client.send_file(
                    entity=event.chat_id,
                    file=qrcode,
                    caption=show_v2ray_service(service, create_service.status),
                    buttons=TextButtons.START_MENU,
                    parse_mode='html',
                )
            else:
                await client.send_message(
                    entity=event.chat_id,
                    message=show_v2ray_service(service, create_service.status),
                    buttons=TextButtons.START_MENU,
                    parse_mode='html',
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
            return
        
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
            
            services = session.query(V2rayServiceModel).filter_by(service_is_deleted=False, user_id=event.sender_id).all()
            
            if not services:
                await event.reply(SERVICE_NOT_FOUND, buttons=TextButtons.START_MENU)
                return
            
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
            await event.reply(my_account_info(user=user), buttons=InlineButtons.MY_ACCOUNT_PANEL)
        
    finally:
        raise StopPropagation
   
    
# NewMessage handler, send help text
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.HELP})", func=filter_user_move))
async def help(event: Message) -> None:
    
    try:
        await event.reply(
            StringsVariableChangable.HELP, 
            buttons=UrlButtons.support_channel(ConfigVariableChangable.SUPPORT_CHANNEL_URL)
            # buttons=(InlineButtons.RULES, await UrlButtons.support_channel(ConfigVariableChangable.SUPPORT_CHANNEL_URL))
        )
    
    finally:
        raise StopPropagation
    

# NewMessage handler, send support 
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.CONTACT_US})", func=filter_user_move))
async def contact_us(event: Message) -> None:
    
    try:
        await event.reply(
            StringsVariableChangable.MESSAGE_TO_SUPPORT_TEXT,
            buttons=InlineButtons.message_to_support_acc_rules(),
            link_preview=False
        )
    
    finally:
        raise StopPropagation
    
    
# NewMessage handler, send deposit panel
@client.on(event=NewMessage(incoming=True, pattern=fr"({TextButtonsString.DEPOSIT_PANEL})", func=filter_user_move))
async def deposit(event: Message) -> None:
    
    try:
    
        await event.reply(SELECT, buttons=InlineButtons.DEPOSIT_PLAN)
    
    finally:
        raise StopPropagation
    

# endregion
