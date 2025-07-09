# region imports

from telethon.events import CallbackQuery, NewMessage, StopPropagation
from telethon.custom import Message
from buttons.inline_buttons import InlineButtonsData, InlineButtons, InlineButtonString
from functions.filters_functions import (
    filter_admin_move,
    filter_set_test_v2ray_deadline,
    filter_set_test_v2ray_limit,
    filter_set_test_v2ray_volume,
    filter_add_v2ray_plan_get_volume,
    filter_add_v2ray_plan_get_deadline,
    filter_add_v2ray_plan_get_price,
    filter_delete_v2ray_plan,
    filter_show_v2ray_plan,
    filter_add_v2ray_plan_get_user_limit,
    filter_set_test_v2ray_inbound,
    filter_add_v2ray_plan_get_name,
)
from functions.step_functions import set_step, delete_step, get_user_step, Parts
from settings.client import client
from settings.database import SessionLocal, ConfigsModel, V2rayPlansModel
from settings.config import ConfigVariableChangable
from settings.strings import (
    ENTER_INBOUND,
    ENTER_DEADLINE,
    ENTER_LIMIT,
    ENTER_VOLUME, 
    ENTER_PRICE,
    ENTER_USER_LIMIT,
    SELECT,
    UPDATED,
    ERROR,
    ENTER_NAME,
    SELECT_PLAN,
    plan_added, 
)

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
        
        set_step(event.sender_id, Parts.CHANGE_INBOUND_TEST_V2RAY)
        await event.edit(ENTER_INBOUND, buttons=InlineButtons.CANCEL_ADMIN)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, open panel for edit v2ray plans
@client.on(event=CallbackQuery(data=InlineButtonsData.V2RAY_PLANS_SETTING, func=filter_admin_move))
async def v2ray_plans_setting(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.edit(SELECT, buttons=InlineButtons.V2RAY_PLANS_SETTING)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, add new v2ray plan
@client.on(event=CallbackQuery(data=InlineButtonsData.ADD_V2RAY_PLAN, func=filter_admin_move))
async def add_v2ray_plan(event: CallbackQuery.Event) -> None:
    
    try:
        
        set_step(event.sender_id, Parts.ADD_V2RAY_PLAN_GET_VOLUME)
        await event.edit(ENTER_VOLUME, buttons=InlineButtons.CANCEL_ADMIN)
        
    finally:
        raise StopPropagation


# CallbackQuery handler, show-delete panel v2ray plans
@client.on(event=CallbackQuery(data=InlineButtonsData.V2RAY_PLANS_SHOW_DELETE, func=filter_admin_move))
async def v2ray_plans_show_delete_panel(event: CallbackQuery.Event) -> None:
    
    try:
        with SessionLocal() as session:
            
            plans = session.query(V2rayPlansModel).all()
            await event.edit(SELECT_PLAN, buttons=InlineButtons.show_delete_v2ray_plans(plans=plans))
        
    finally:
        raise StopPropagation


# CallbackQuery handler, remove v2ray plans
@client.on(event=CallbackQuery(func=filter_delete_v2ray_plan))
async def v2ray_plans_delete(event: CallbackQuery.Event) -> None:
    
    try:
        plan_id = int(str(event.data.decode()).replace(InlineButtonsData.DELETE_V2RAY_PLAN.decode(), ""))
        with SessionLocal() as session:
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(UPDATED, buttons=InlineButtons.V2RAY_MANAGMENT)
                return
            
            session.delete(plan)
            session.commit()
            plans = session.query(V2rayPlansModel).all()
            await event.edit(UPDATED, buttons=InlineButtons.show_delete_v2ray_plans(plans=plans))
            
    except Exception as e:
        await event.answer(ERROR)
    
    finally:
        raise StopPropagation


# CallbackQuery handler, show v2ray plans
@client.on(event=CallbackQuery(func=filter_show_v2ray_plan))
async def v2ray_plans_show(event: CallbackQuery.Event) -> None:
    
    try:
        plan_id = int(str(event.data.decode()).replace(InlineButtonsData.SHOW_V2RAY_PLANS.decode(), ""))
        with SessionLocal() as session:
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(UPDATED, buttons=InlineButtons.V2RAY_MANAGMENT)
                return
            
            await event.answer(InlineButtonString.show_plan(plan=plan), alert=True)
    
    except Exception as e:
        print(e)
        await event.answer(ERROR, alert=True)
    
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


# NewMessage handler, change deadline in test v2ray
@client.on(event=NewMessage(incoming=True, func=filter_set_test_v2ray_inbound))
async def change_inbound_test_v2ray(event: Message) -> None:
    
    try:
        
        with SessionLocal() as session:
            config = session.query(ConfigsModel).first()
            config.test_v2ray_inbound = event.message.message
            ConfigVariableChangable.TEST_V2RAY_INBOUND = event.message.message
            session.commit()
            
        await event.reply(UPDATED, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    except:
        await event.reply(ERROR, buttons=InlineButtons.TEST_V2RAY_SETTING)
        
    finally:
        
        delete_step(user_id=event.sender_id)
        raise StopPropagation


# NewMessage handler, add v2ray plan, get volume
@client.on(event=NewMessage(incoming=True, pattern=r"^[0-9]*$", func=filter_add_v2ray_plan_get_volume))
async def add_v2ray_plan_get_volume(event: Message) -> None:
    
    try:
        
        set_step(
            user_id=event.sender_id, 
            step=Parts.ADD_V2RAY_PLAN_GET_DEADLINE,
            v2ray_volume=int(event.message.message),
        )
        await event.reply(ENTER_DEADLINE, buttons=InlineButtons.CANCEL_ADMIN)
        
    except:
        delete_step(user_id=event.sender_id)
        await event.reply(ERROR, buttons=InlineButtons.V2RAY_PLANS_SETTING)
        
    finally:
        raise StopPropagation


# NewMessage handler, add v2ray plan, get deadline
@client.on(event=NewMessage(incoming=True, pattern=r"^[0-9]*$", func=filter_add_v2ray_plan_get_deadline))
async def add_v2ray_plan_get_deadline(event: Message) -> None:
    
    try:
        
        user_step = get_user_step(event.sender_id)
        
        set_step(
            user_id=event.sender_id, 
            step=Parts.ADD_V2RAY_PLAN_GET_USER_LIMIT,
            v2ray_volume=user_step.v2ray_volume,
            v2ray_deadline=int(event.message.message)
        )
        await event.reply(ENTER_USER_LIMIT, buttons=InlineButtons.CANCEL_ADMIN)
        
    except:
        delete_step(user_id=event.sender_id)
        await event.reply(ERROR, buttons=InlineButtons.V2RAY_PLANS_SETTING)
        
    finally:
        raise StopPropagation


# NewMessage handler, add v2ray plan, get user limit
@client.on(event=NewMessage(incoming=True, pattern=r"^[0-9]*$", func=filter_add_v2ray_plan_get_user_limit))
async def add_v2ray_plan_get_user_limit(event: Message) -> None:
    
    try:
        
        user_step = get_user_step(event.sender_id)
        
        set_step(
            user_id=event.sender_id, 
            step=Parts.ADD_V2RAY_PLAN_GET_PRICE,
            v2ray_volume=user_step.v2ray_volume,
            v2ray_deadline=user_step.v2ray_deadline,
            number_geted=int(event.message.message),
        )
        await event.reply(ENTER_PRICE, buttons=InlineButtons.CANCEL_ADMIN)
        
    except:
        delete_step(user_id=event.sender_id)
        await event.reply(ERROR, buttons=InlineButtons.V2RAY_PLANS_SETTING)
        
    finally:
        raise StopPropagation


# NewMessage handler, add v2ray plan, get price
@client.on(event=NewMessage(incoming=True, pattern=r"^[0-9]*\.?[0-9]*$", func=filter_add_v2ray_plan_get_price))
async def add_v2ray_plan_get_price(event: Message) -> None:
    
    try:
        
        user_step = get_user_step(event.sender_id)
        
        set_step(
            user_id=event.sender_id, 
            step=Parts.ADD_V2RAY_PLAN_GET_NAME,
            v2ray_volume=user_step.v2ray_volume,
            v2ray_deadline=user_step.v2ray_deadline,
            number_geted=user_step.number_geted,
            v2ray_price=float(event.message.message)
        )
        await event.reply(ENTER_NAME, buttons=InlineButtons.CANCEL_ADMIN)
        
    except:
        delete_step(user_id=event.sender_id)
        await event.reply(ERROR, buttons=InlineButtons.V2RAY_PLANS_SETTING)
        
    finally:
        raise StopPropagation


# NewMessage handler, add v2ray plan, get name
@client.on(event=NewMessage(incoming=True, pattern=r".*", func=filter_add_v2ray_plan_get_name))
async def add_v2ray_plan_get_name(event: Message) -> None:
    
    try:
        
        user_step = get_user_step(event.sender_id)

        plan = V2rayPlansModel(
            plan_name=str(event.message.message),
            plan_volume=user_step.v2ray_volume,
            plan_deadline=user_step.v2ray_deadline,
            plan_user_limit=user_step.number_geted,
            plan_price=user_step.v2ray_price,
        )
        
        with SessionLocal() as session:
            session.add(plan)
            session.commit()
            await event.reply(plan_added(plan=plan), buttons=InlineButtons.V2RAY_PLANS_SETTING)
        
    except Exception as e:
        print(e)
        await event.reply(ERROR, buttons=InlineButtons.V2RAY_PLANS_SETTING)
        
    finally:
        
        delete_step(user_id=event.sender_id)
        raise StopPropagation

# endregion
