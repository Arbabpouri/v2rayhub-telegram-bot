# region imports

from telethon.events import CallbackQuery, StopPropagation
from buttons.inline_buttons import InlineButtons, InlineButtonsData
from buttons.text_buttons import TextButtons
from settings.strings import (
    BACKED, 
    SERVICE_NOT_FOUND, 
    SELECT_SERVICE, 
    PLAN_NOT_FOUND, 
    DEACTIVE, 
    SELECT_PLAN,
    SELECT,
    my_account_info
)
from functions.filters_functions import filter_admin_move, filter_user_move
from settings.client import client
from settings.database import SessionLocal, V2rayServiceModel, V2rayPlansModel, UserModel
from settings.config import ConfigVariableChangable

# endregion


# region CallBackQuery Handlers

# CallbackQuery handler, back to admin panel
@client.on(event=CallbackQuery(data=InlineButtonsData.BACK_TO_ADMIN, func=filter_admin_move))
async def back_to_admin_panel(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.edit(BACKED, buttons=InlineButtons.ADMIN_PANEL)
    
    finally:
        raise StopPropagation
    
    
# CallbackQuery handler, back to admin settings
@client.on(event=CallbackQuery(data=InlineButtonsData.BACK_TO_ADMIN_SETTING, func=filter_admin_move))
async def back_to_admin_setting(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.edit(BACKED, buttons=InlineButtons.ADMIN_SETTING)
    
    finally:
        raise StopPropagation
    

# CallbackQuery handler, back to bot settings
@client.on(event=CallbackQuery(data=InlineButtonsData.BACK_TO_CONFIGS_SETTING, func=filter_admin_move))
async def back_to_bot_setting(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.edit(BACKED, buttons=InlineButtons.CONFIGS_PANEL)
    
    finally:
        raise StopPropagation


# CallbackQuery handler, back to bot settings
@client.on(event=CallbackQuery(data=InlineButtonsData.BACK_TO_BUY_PLANS, func=filter_admin_move))
async def back_to_bot_setting(event: CallbackQuery.Event) -> None:
    
    try:
        
        
        if not ConfigVariableChangable.ACTIVE_DEACTIVE_SELL_SERVICE:
            await event.delete()
            await event.reply(DEACTIVE, buttons=TextButtons.START_MENU)
            return
        
        with SessionLocal() as session:
            plans = session.query(V2rayPlansModel).all()
            if not plans:
                await event.delete()
                await event.reply(PLAN_NOT_FOUND, buttons=TextButtons.START_MENU)
            else:
                await event.edit(SELECT_PLAN, buttons=InlineButtons.show_v2ray_plans(plans=plans))
    
    finally:
        raise StopPropagation
 

# CallbackQuery handler, back to show services
@client.on(event=CallbackQuery(data=InlineButtonsData.BACK_TO_SHOW_SERVICES, func=filter_user_move))
async def back_to_show_services(event: CallbackQuery.Event) -> None:
    
    try:
                
        with SessionLocal() as session:
            
            services = session.query(V2rayServiceModel).filter_by(user_id=event.sender_id, service_is_deleted=False).all()
            
            if not services:
                await event.respond(SERVICE_NOT_FOUND, buttons=TextButtons.START_MENU)
                raise StopPropagation
            
            await event.edit(SELECT_SERVICE, buttons=InlineButtons.show_services(services=services))    
    
    finally:
        raise StopPropagation


# CallbackQuery handler, back to show account info
@client.on(event=CallbackQuery(data=InlineButtonsData.BACK_TO_MY_ACCOUNT, func=filter_user_move))
async def back_to_my_account(event: CallbackQuery.Event) -> None:
    
    try:
        
        with SessionLocal() as session:
            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            await event.edit(my_account_info(user=user), buttons=InlineButtons.MY_ACCOUNT_PANEL)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, back to deposit panel
@client.on(event=CallbackQuery(data=InlineButtonsData.BACK_TO_MY_ACCOUNT, func=filter_user_move))
async def back_to_my_account(event: CallbackQuery.Event) -> None:
    
    try:
        
        await event.delete()
        await event.respond(SELECT, buttons=InlineButtons.DEPOSIT_PLAN)
        
    finally:
        raise StopPropagation


# endregion


# region NewMessage Handlers
