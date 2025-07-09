# region imports

import shortuuid
from io import BytesIO
from datetime import datetime, timedelta
from telethon.events import CallbackQuery, StopPropagation, NewMessage
from apis.marzban import MarzbanClient
from buttons.inline_buttons import InlineButtonsData, InlineButtons, BackToEnum
from buttons.text_buttons import TextButtons
from settings.client import client
from settings.database import SessionLocal, UserModel, V2rayPlansModel, V2rayServiceModel
from settings.strings import (
    SERVICE_NOT_FOUND,
    V2RAY_SERVICE_HELP,
    PLAN_NOT_FOUND,
    LOW_BALANCE, 
    ERROR, 
    WAIT,
    SELECT_PLAN,
    LOW_BALANCE,
    SERVICE_DELETED,
    ENTER_SERVICE_NAME,
    service_v2ray_name_edited,
    show_v2ray_service,
    show_plans, 
)
from functions.qrcode_functions import make_qrcode
from functions.step_functions import Parts, set_step, delete_step, get_user_step
from functions.filters_functions import (
    filter_user_move,
    filter_delete_v2ray_service,
    filter_acc_delete_v2ray_service,
    filter_v2ray_service_qrcode,
    filter_buy_v2ray_plan,
    filter_acc_buy_v2ray_plan,
    filter_select_v2ray_service,
    filter_change_sub_url_v2ray_service,
    filter_show_plans_extension_service,
    filter_select_plan_extension_service,
    filter_acc_plan_extension_service,
    filter_help_manage_v2ray,
    filter_change_v2ray_service_name_set_step,
    filter_change_v2ray_service_name,
    filter_v2ray_service_setting_panel,
)

# endregion

# region CallbackQuery Handlers

# CallbackQuery Handler, select v2ray service for show info
@client.on(event=CallbackQuery(func=filter_v2ray_service_setting_panel))
async def v2ray_service_setting_panel(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id = str(event.data.decode()).replace(InlineButtonsData.V2RAY_SERVICE_SETTING_PANEL.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            marzban_client = MarzbanClient()
            service_info = await marzban_client.get_user(username=service.service_username)
                
            await event.edit(
                show_v2ray_service(service, service_info.status if service_info else None),
                buttons=InlineButtons.v2ray_service_settings(service=service),
                parse_mode='html',
            )
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, select plan for buy
@client.on(event=CallbackQuery(func=filter_buy_v2ray_plan))
async def buy_v2ray_plan(event: CallbackQuery.Event) -> None:
    
    try:
        
        plan_id = str(event.data.decode()).replace(InlineButtonsData.BUY_V2RAY_SERVICE.decode(), '')
        
        if not plan_id.isnumeric():
            return
        
        plan_id = int(plan_id)
            
        with SessionLocal() as session:
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(PLAN_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.BUY_PLANS))
                return
            
            await event.edit(show_plans(plan), buttons=InlineButtons.buy_plan_buttons(plan_id=plan.id))
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, select plan for acc buy
@client.on(event=CallbackQuery(func=filter_acc_buy_v2ray_plan))
async def acc_buy_v2ray_plan(event: CallbackQuery.Event) -> None:
    
    try:
        
        wait_message = None
        set_step(event.sender_id, Parts.BUY_V2RAY_SERVICE)
        plan_id = str(event.data.decode()).replace(InlineButtonsData.ACC_BUY_V2RAY_SERVICE.decode(), '')
        
        if not plan_id.isnumeric():
            return
        
        plan_id = int(plan_id)
            
        with SessionLocal() as session:
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(PLAN_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.BUY_PLANS))
                return

            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            
            if user.balance < plan.plan_price:
                
                await event.delete()
                await event.respond(LOW_BALANCE, buttons=InlineButtons.DEPOSIT_PLAN)
                return
            
            wait_message = await event.respond(WAIT)
            
            time_now = datetime.now()
            
            marzban = MarzbanClient()
            
            service_id = shortuuid.uuid()[:8]
            
            service = V2rayServiceModel(
                service_id=service_id,
                service_name=service_id,
                service_volume=plan.plan_volume,
                service_user_limit=plan.plan_user_limit,
                service_created_time=time_now,
                service_expire_time=time_now + timedelta(plan.plan_deadline),
                service_price=plan.plan_price,
                user_id=event.sender_id
                
            )
            
            create_service = await marzban.create_user(
                username=service.service_username,
                data_volume=service.service_volume * 1024 * 1024 * 1024, # GB to Byte
                expire_timestap=int(service.service_expire_time.timestamp()),
            )
            
            if not create_service:
                await event.edit(ERROR, buttons=InlineButtons.back_to(BackToEnum.BUY_PLANS))
                return
            
            
            qrcode = await make_qrcode(create_service.subscription_url)
            service.service_sub_url = create_service.subscription_url
            service.qrcode_sub = qrcode.getvalue()
            qrcode.seek(0)
            session.add(service)
            
            await event.delete()
            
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
            
            user.balance -= service.service_price
            
            session.commit()
    
    except Exception as e:
        print(e)
        
    finally:
        
        if wait_message:
            await wait_message.delete()
        
        delete_step(event.sender_id)
        raise StopPropagation


# CallbackQuery Handler, select v2ray service for show info
@client.on(event=CallbackQuery(func=filter_select_v2ray_service))
async def select_v2ray_service(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id = str(event.data.decode()).replace(InlineButtonsData.SELECT_V2RAY_SERVICE.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            marzban_client = MarzbanClient()
            service_info = await marzban_client.get_user(username=service.service_username)
                
            await event.edit(
                show_v2ray_service(service, service_info.status if service_info else None),
                buttons=InlineButtons.service_works(service=service),
                parse_mode='html',
            )
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, show plans for extension v2ray service
@client.on(event=CallbackQuery(func=filter_show_plans_extension_service))
async def show_plans_extension_service(event: CallbackQuery.Event) -> None:
    
    try:
        
        await event.delete()
        service_id = str(event.data.decode()).replace(InlineButtonsData.EXTENSION_SERVICE.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.respond(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            plans = session.query(V2rayPlansModel)
            
            if service.service_volume:
                plans = plans.filter(V2rayPlansModel.plan_volume > 0).all()
            else:
                plans = plans.filter(V2rayPlansModel.plan_volume == 0).all()
            
            if not plans:
                await event.respond(PLAN_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            await event.respond(SELECT_PLAN, buttons=InlineButtons.show_plans_extension_service(plans, service_id=service_id))
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, select plans for extension v2ray service
@client.on(event=CallbackQuery(func=filter_select_plan_extension_service))
async def select_plan_extension_service(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id, plan_id = str(event.data.decode()).replace(InlineButtonsData.SELECT_PLAN_EXTENSION_SERVICE.decode(), '').split("_")
        
        if not service_id.isnumeric() or not plan_id.isnumeric():
            return
        
        service_id = int(service_id)
        plan_id = int(plan_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(user_id=event.sender_id, id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(PLAN_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            await event.edit(show_plans(plan=plan), buttons=InlineButtons.acc_extension_v2ray_service(service_id=service_id, plan_id=plan_id))
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, acc plans for extension v2ray service
@client.on(event=CallbackQuery(func=filter_acc_plan_extension_service))
async def acc_plan_extension_service(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id, plan_id = str(event.data.decode()).replace(InlineButtonsData.ACC_EXTENSION_V2RAY_SERVICE.decode(), '').split("_")
        
        if not service_id.isnumeric() or not plan_id.isnumeric():
            return
        
        service_id = int(service_id)
        plan_id = int(plan_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(user_id=event.sender_id, id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            plan = session.query(V2rayPlansModel).filter_by(id=plan_id).first()
            
            if not plan:
                await event.edit(PLAN_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            user = session.query(UserModel).filter_by(user_id=event.sender_id).first()
            
            if user.balance < plan.plan_price:
                await event.delete()
                await event.respond(LOW_BALANCE, buttons=InlineButtons.DEPOSIT_PLAN)
                return
            
            user.balance -= plan.plan_price
            service.service_expire_time += timedelta(days=plan.plan_deadline)
            service.service_volume += plan.plan_volume
            service.service_user_limit = 0 if min(service.service_user_limit, plan.plan_user_limit) == 0 else max(service.service_user_limit, plan.plan_user_limit)
            service.is_test_service = False
            
            marzban_client = MarzbanClient()
            
            modify_service = await marzban_client.modify_user(
                username=service.service_username,
                data_volume=service.service_volume * 1024 * 1024 * 1024, # GB to Bytes,
                expire_timestap=int(service.service_expire_time.timestamp()),
            )
            
            if not modify_service:
                await event.delete()
                await event.reply(ERROR, buttons=TextButtons.START_MENU)
                return
            
            session.commit()
            
            if service.qrcode_sub:
                file = BytesIO(service.qrcode_sub)
                file.name = 'qrcode.png'
                file.seek(0)
                await event.delete()
                
                await client.send_file(
                    event.chat_id,
                    file=file,
                    caption=show_v2ray_service(service, modify_service.status),
                    buttons=InlineButtons.back_to(BackToEnum.SHOW_SERVICES),
                    parse_mode='html',
                )
            else:
                await event.edit(
                    show_v2ray_service(service, modify_service.status),
                    buttons=InlineButtons.back_to(BackToEnum.SHOW_SERVICES),
                    parse_mode='html',
                )
                
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, send sub url -> qrcode
@client.on(event=CallbackQuery(func=filter_v2ray_service_qrcode))
async def v2ray_service_qrcode(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id = str(event.data.decode()).replace(InlineButtonsData.GET_V2RAY_SERVICE_QRCODE.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
        await event.edit(WAIT)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(user_id=event.sender_id, id=service_id).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            marzban_client = MarzbanClient()
            service_info = await marzban_client.get_user(username=service.service_username)
            
            file = None
            
            if service.qrcode_sub:
                file = BytesIO(service.qrcode_sub)
            else:
                file = await make_qrcode(service.service_sub_url)
                
                if file:
                    service.qrcode_sub = file.getvalue()
                    session.commit()

            if file:
                await event.delete()
                file.name = "qrcode.png"
                file.seek(0)
                await client.send_file(
                    event.chat_id,
                    file,
                    caption=show_v2ray_service(service, service_info.status if service_info else None),
                    buttons=InlineButtons.service_works(service=service),
                    parse_mode='html',
                )
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, show v2ray service helps
@client.on(event=CallbackQuery(func=filter_help_manage_v2ray))
async def v2ray_service_helps(event: CallbackQuery.Event) -> None:
    
    try:

        service_id = str(event.data.decode()).replace(InlineButtonsData.HELP_MANAGE_V2RAY_SERVICE.decode(), '')
        if not service_id.isnumeric():
            return
        service_id = int(service_id)
        await event.edit(V2RAY_SERVICE_HELP, buttons=InlineButtons.back_to(InlineButtonsData.select_v2ray_service(service_id)))
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, delete v2ray service
@client.on(event=CallbackQuery(func=filter_delete_v2ray_service))
async def delete_v2ray_service(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id = str(event.data.decode()).replace(InlineButtonsData.DELETE_V2RAY_SERVICE.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            marzban_client = MarzbanClient()
            service_info = await marzban_client.get_user(username=service.service_username)
                
            await event.edit(
                show_v2ray_service(service, service_info.status if service_info else None),
                buttons=InlineButtons.acc_delete_v2ray_service(service_id=service_id),
                parse_mode='html',
            )
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, acc delete v2ray service
@client.on(event=CallbackQuery(func=filter_acc_delete_v2ray_service))
async def acc_delete_v2ray_service(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id = str(event.data.decode()).replace(InlineButtonsData.ACC_DELETE_V2RAY_SERVICE.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            marzban_client = MarzbanClient()
            delete_service = await marzban_client.delete_user(username=service.service_username)
            
            if not delete_service:
                await event.edit(ERROR,  buttons=InlineButtons.back_to(BackToEnum.SHOW_SERVICES))
                return
            
            session.delete(service)
            session.commit()
            
            await event.edit(SERVICE_DELETED, buttons=InlineButtons.back_to(BackToEnum.SHOW_SERVICES))
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, select v2ray service for show info
@client.on(event=CallbackQuery(func=filter_change_sub_url_v2ray_service))
async def change_sub_url_v2ray_service(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id = str(event.data.decode()).replace(InlineButtonsData.CHANGE_URL_V2RAY_SERVICE.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
        
        await event.edit(WAIT)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            marzban_client = MarzbanClient()
            service_info = await marzban_client.change_sub_url(username=service.service_username)

            if not service_info:

                await event.edit(ERROR, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
            
            service.service_sub_url = service_info.subscription_url
            
            file = await make_qrcode(service.service_sub_url)
                
            if file:
                service.qrcode_sub = file.getvalue()
            
                await event.delete()
                file.name = "qrcode.png"
                file.seek(0)
                await client.send_file(
                    event.chat_id,
                    file,
                    caption=show_v2ray_service(service, service_info.status if service_info else None),
                    buttons=InlineButtons.service_works(service=service),
                    parse_mode='html',
                )
                
                session.commit()
            
            else:
                
                await event.edit(ERROR, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# CallbackQuery Handler, select v2ray service for show info
@client.on(event=CallbackQuery(func=filter_change_v2ray_service_name_set_step))
async def change_v2ray_service_name_set_step(event: CallbackQuery.Event) -> None:
    
    try:
        
        service_id = str(event.data.decode()).replace(InlineButtonsData.CHANGE_V2RAY_SERVICE_NAME.decode(), '')
        
        if not service_id.isnumeric():
            return
        
        service_id = int(service_id)
            
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=service_id, service_is_deleted=False).first()
            
            if not service:
                await event.edit(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(back_to=BackToEnum.SHOW_SERVICES))
                return
        
            set_step(event.sender_id, Parts.CHANGE_V2RAY_SERVICE_NAME, number_geted=service.id)
            
        await event.delete()
        await event.respond(ENTER_SERVICE_NAME, buttons=TextButtons.CANCEL_USER, parse_mode='html')
    
    except Exception as e:
        print(e)
        
    finally:
        raise StopPropagation


# endregion


# region NewMessage Handlers

# NewMessage Handler, change v2ray service name
@client.on(event=NewMessage(incoming=True, pattern=r"[A-Za-z0-9 ]{0,50}$", func=filter_change_v2ray_service_name))
async def change_v2ray_service_name(event: CallbackQuery.Event) -> None:
    
    try:
        
        user_step = get_user_step(event.sender_id)
        new_name = str(event.message.message)
        
        with SessionLocal() as session:
            
            service = session.query(V2rayServiceModel).filter_by(id=user_step.number_geted).first()
            
            if not service:
                
                await event.reply(SERVICE_NOT_FOUND, buttons=InlineButtons.back_to(BackToEnum.SHOW_SERVICES))
                return
            
            service.service_name = new_name
            session.commit()
            
            await event.reply(service_v2ray_name_edited(new_name), buttons=InlineButtons.back_to(InlineButtonsData.select_v2ray_service(user_step.number_geted)))
            
        
    except Exception as e:
        print("error in change_sub_url_v2ray_service :", e)
        await event.reply(ERROR, buttons=InlineButtons.back_to(InlineButtonsData.select_v2ray_service(user_step.number_geted)))
        
    finally:
        delete_step(event.sender_id)
        raise StopPropagation


# endregion