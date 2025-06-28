# region imports

from telethon.events import CallbackQuery, NewMessage, StopPropagation
from telethon.custom import Message
from buttons.inline_buttons import InlineButtonsData, InlineButtons
from functions.filters_functions import (
    filter_admin_move,
    filter_set_test_v2ray_deadline,
    filter_set_test_v2ray_limit,
    filter_set_test_v2ray_volume,
)
from functions.step_functions import set_step, delete_step, Parts
from settings.client import client
from settings.database import SessionLocal, ConfigsModel
from settings.strings import SELECT, ENTER_DEADLINE, ENTER_LIMIT, ENTER_VOLUME, UPDATED, ERROR
from settings.config import ConfigVariableChangable

# endregion


# region CallbackQuery Handlers


# CallbackQuery handler, open panel for edit v2ray plans, prices, ...
@client.on(event=CallbackQuery(data=InlineButtonsData.V2RAY_MANAGMENT, func=filter_admin_move))
async def v2ray_managment(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.edit(SELECT, buttons=InlineButtons.V2RAY_MANAGMENT)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, open panel for change test v2ray configs
@client.on(event=CallbackQuery(data=InlineButtonsData.TEST_V2RAY_SETTING, func=filter_admin_move))
async def test_v2ray_setting(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.edit(SELECT, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, change volume in test v2ray set step
@client.on(event=CallbackQuery(data=InlineButtonsData.CHANGE_TEST_V2RAY_VOLUME, func=filter_admin_move))
async def change_volume_test_v2ray_set_step(event: CallbackQuery.Event) -> None:
    
    try:
        
        set_step(event.sender_id, Parts.CHANGE_VOLUME_TEST_V2RAY)
        await event.edit(ENTER_VOLUME, buttons=InlineButtons.CANCEL_ADMIN)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, change limit in test v2ray set step
@client.on(event=CallbackQuery(data=InlineButtonsData.CHANGE_TEST_V2RAY_LIMIT, func=filter_admin_move))
async def change_limit_test_v2ray_set_step(event: CallbackQuery.Event) -> None:
    
    try:
        
        set_step(event.sender_id, Parts.CHANGE_LIMIT_TEST_V2RAY)
        await event.edit(ENTER_LIMIT, buttons=InlineButtons.CANCEL_ADMIN)
        
    finally:
        raise StopPropagation
    

# CallbackQuery handler, change deadline in test v2ray set step
@client.on(event=CallbackQuery(data=InlineButtonsData.CHANGE_TEST_V2RAY_DEADLINE, func=filter_admin_move))
async def change_deadline_test_v2ray_set_step(event: CallbackQuery.Event) -> None:
    
    try:
        
        set_step(event.sender_id, Parts.CHANGE_DEADLINE_TEST_V2RAY)
        await event.edit(ENTER_DEADLINE, buttons=InlineButtons.CANCEL_ADMIN)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, change inbound in test v2ray set step
@client.on(event=CallbackQuery(data=InlineButtonsData.CHANGE_TEST_V2RAY_INBOUND, func=filter_admin_move))
async def change_invound_test_v2ray(event: CallbackQuery.Event) -> None:
    
    try:
        
        await event.answer("دندون رو جیگر بزار", alert=True)
        
    finally:
        raise StopPropagation


# endregion



# region NewMessage Handlers


# NewMessage handler, change deadline in test v2ray
@client.on(event=NewMessage(incoming=True, pattern=r"^[0-9]*$", func=filter_set_test_v2ray_deadline))
async def change_deadline_test_v2ray(event: Message) -> None:
    
    try:
        num = str(event.message.message)
        with SessionLocal() as session:
            config = session.query(ConfigsModel).first()
            config.test_v2ray_deadline = num
            ConfigVariableChangable.TEST_V2RAY_DEADLINE = num
            session.commit()
            
        await event.reply(UPDATED, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    except:
        await event.reply(ERROR, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    finally:
        
        delete_step(user_id=event.sender_id)
        raise StopPropagation


# NewMessage handler, change limit in test v2ray
@client.on(event=NewMessage(incoming=True, pattern=r"^[0-9]*$", func=filter_set_test_v2ray_limit))
async def change_limit_test_v2ray(event: Message) -> None:
    
    try:
        num = str(event.message.message)
        with SessionLocal() as session:
            config = session.query(ConfigsModel).first()
            config.test_v2ray_limit = num
            ConfigVariableChangable.TEST_V2RAY_LIMIT = num
            session.commit()
            
        await event.reply(UPDATED, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    except:
        await event.reply(ERROR, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    finally:
        
        delete_step(user_id=event.sender_id)
        raise StopPropagation
    
    
# NewMessage handler, change deadline in test v2ray
@client.on(event=NewMessage(incoming=True, pattern=r"^[0-9]*$", func=filter_set_test_v2ray_volume))
async def change_volume_test_v2ray(event: Message) -> None:
    
    try:
        num = str(event.message.message)
        with SessionLocal() as session:
            config = session.query(ConfigsModel).first()
            config.test_v2ray_volume = num
            ConfigVariableChangable.TEST_V2RAY_VOLUME = num
            session.commit()
            
        await event.reply(UPDATED, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    except:
        await event.reply(ERROR, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    finally:
        
        delete_step(user_id=event.sender_id)
        raise StopPropagation


# endregion
