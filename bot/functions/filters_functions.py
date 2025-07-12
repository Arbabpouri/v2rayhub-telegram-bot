# region imports

from telethon.types import MessageMediaPhoto
from models import UserModel
from settings.database import SessionLocal
from functions.step_functions import get_user_step, Parts
from buttons.inline_buttons import InlineButtonsData
from settings.config import FACTORS_CHANNEL_ID, INBOUNDS

# endregion

# region rules

async def user_is_admin(user_id: int) -> bool:
    
    with SessionLocal() as session:
        return bool(session.query(UserModel).filter_by(user_id=int(user_id), is_admin=True).first())
    
async def filter_user_move(event) -> bool:
    return event.is_private and not get_user_step(event.sender_id)

async def filter_admin_move(event) -> bool:
    return (
        event.is_private and 
        await user_is_admin(user_id=event.sender_id) and 
        not get_user_step(event.sender_id)
    )

async def filter_add_admin(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.ADD_ADMIN and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_del_admin(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.DELETE_ADMIN and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_rule(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_RULES_TEXT and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_help(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_HELP_TEXT and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_start_menu(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_START_MENU and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_message_to_support(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_MESSAGE_TO_SUPPORT and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_card_info(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_CARD_INFO and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_support_channel(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_SUPPORT_CHANNEL and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_set_referral_bonus(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_REFERRAL_BONUS and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_set_entry_prize(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_ENTERY_PRIZE and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_add_channel(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.ADD_CHANNEL and 
        await user_is_admin(event.sender_id)
    )  

async def filter_delete_channel(event) -> bool:
    return (
        await filter_admin_move(event) and
        str(event.data.decode()).startswith(InlineButtonsData.DELETE_CHANNEL.decode())
    )

async def filter_get_message_send_users(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step in (Parts.SEND_TO_USERS, Parts.FORWARD_TO_USERS) and 
        await user_is_admin(event.sender_id)
    )

async def filter_get_user_send(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step in (Parts.SEND_TO_USER, Parts.FORWARD_TO_USER) and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_get_message_send_user(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step in (Parts.GET_MESSAGE_SEND_TO_USER, Parts.GET_MESSAGE_FORWARD_TO_USER) and 
        await user_is_admin(event.sender_id)
    )

async def filter_ban_user(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.BAN_USER and 
        await user_is_admin(event.sender_id)
    )

async def filter_unban_user(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.UNBAN_USER and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_user_info(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.SHOW_USER_INFO and 
        await user_is_admin(event.sender_id)
    )

async def filter_get_user_for_work(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step in (Parts.GET_USER_FOR_INCREASE_BALANCE, Parts.GET_USER_FOR_REDUCE_BALANCE) and 
        await user_is_admin(event.sender_id)
    )

async def filter_increase_user_balance(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.INCREASE_USER_BALANCE and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_reduce_user_balance(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.REDUCE_USER_BALANCE and 
        await user_is_admin(event.sender_id)
    )

async def filter_get_number_for_deposit_card(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.GET_NUMBER_FOR_DEPOSIT_CARD
    )

async def filter_get_factor_for_deposit_card(event) -> bool:

    if not event.is_private or not isinstance(event.media, MessageMediaPhoto):
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.GET_FACTOR_FOR_DEPOSIT_CARD
    )

async def filter_acc_factor(event) -> bool:
    
    return (
        event.is_channel and
        event.original_update.peer.channel_id == FACTORS_CHANNEL_ID and
        str(event.data.decode()).startswith(InlineButtonsData.ACC_FACTOR.decode()) and 
        await user_is_admin(event.sender_id)
    )

async def filter_reject_factor(event) -> bool:
    return (
        event.is_channel and
        event.original_update.peer.channel_id == FACTORS_CHANNEL_ID and
        str(event.data.decode()).startswith(InlineButtonsData.REJECT_FACTOR.decode()) and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_test_v2ray_inbound(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_INBOUND_TEST_V2RAY and 
        event.message.message in INBOUNDS and
        await user_is_admin(event.sender_id)
    )

async def filter_set_test_v2ray_volume(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_VOLUME_TEST_V2RAY and 
        await user_is_admin(event.sender_id)
    )

async def filter_set_test_v2ray_deadline(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_DEADLINE_TEST_V2RAY and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_set_test_v2ray_limit(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_LIMIT_TEST_V2RAY and 
        await user_is_admin(event.sender_id)
    )

async def filter_add_v2ray_plan_get_volume(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.ADD_V2RAY_PLAN_GET_VOLUME and 
        await user_is_admin(event.sender_id)
    )
    
async def filter_add_v2ray_plan_get_deadline(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.ADD_V2RAY_PLAN_GET_DEADLINE and 
        await user_is_admin(event.sender_id)
    )

async def filter_add_v2ray_plan_get_user_limit(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.ADD_V2RAY_PLAN_GET_USER_LIMIT and 
        await user_is_admin(event.sender_id)
    )

async def filter_add_v2ray_plan_get_price(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.ADD_V2RAY_PLAN_GET_PRICE and 
        await user_is_admin(user_id=event.sender_id)
    )

async def filter_add_v2ray_plan_get_name(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.ADD_V2RAY_PLAN_GET_NAME and 
        await user_is_admin(user_id=event.sender_id)
    )

async def filter_delete_v2ray_plan(event) -> bool:
    return (
        await filter_admin_move(event) and
        str(event.data.decode()).startswith(InlineButtonsData.DELETE_V2RAY_PLAN.decode())
    )

async def filter_show_v2ray_plan(event) -> bool:
    
    return (
        await filter_admin_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.SHOW_V2RAY_PLANS.decode())
    )

async def filter_buy_v2ray_plan(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.BUY_V2RAY_SERVICE.decode())
    )

async def filter_acc_buy_v2ray_plan(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.ACC_BUY_V2RAY_SERVICE.decode())
    )

async def filter_select_v2ray_service(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.SELECT_V2RAY_SERVICE.decode())
    )

async def filter_show_plans_extension_service(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.EXTENSION_SERVICE.decode())
    )

async def filter_select_plan_extension_service(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.SELECT_PLAN_EXTENSION_SERVICE.decode())
    )

async def filter_acc_plan_extension_service(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.ACC_EXTENSION_V2RAY_SERVICE.decode())
    )

async def filter_v2ray_service_qrcode(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.GET_V2RAY_SERVICE_QRCODE.decode())
    )

async def filter_delete_v2ray_service(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.DELETE_V2RAY_SERVICE.decode())
    )

async def filter_acc_delete_v2ray_service(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.ACC_DELETE_V2RAY_SERVICE.decode())
    )

async def filter_change_sub_url_v2ray_service(event) -> bool:
    return (
        await filter_user_move(event) and                              
        str(event.data.decode()).startswith(InlineButtonsData.CHANGE_URL_V2RAY_SERVICE.decode())
    )

async def filter_help_manage_v2ray(event) -> bool:
    return (
        await filter_user_move(event) and
        str(event.data.decode()).startswith(InlineButtonsData.HELP_MANAGE_V2RAY_SERVICE.decode())
    )
    
async def filter_change_v2ray_service_name_set_step(event) -> bool:
    return (
        await filter_user_move(event) and
        str(event.data.decode()).startswith(InlineButtonsData.CHANGE_V2RAY_SERVICE_NAME.decode())
    )
 
async def filter_v2ray_service_setting_panel(event) -> bool:
    return (
        await filter_user_move(event) and
        str(event.data.decode()).startswith(InlineButtonsData.V2RAY_SERVICE_SETTING_PANEL.decode())
    )

async def filter_change_v2ray_service_name(event) -> bool:
    if not event.is_private:
        return False
    user_step = get_user_step(event.sender_id)
    return (
        user_step and
        user_step.step == Parts.CHANGE_V2RAY_SERVICE_NAME
    )
    
async def filter_show_factors(event) -> bool:
    return (
        await filter_user_move(event) and
        str(event.data.decode()).startswith(InlineButtonsData.SHOW_FACTORS.decode())
    )

async def filter_message_to_admin_sleep_time(event) -> bool:
    return (
        await filter_user_move(event) and
        str(event.data.decode()).startswith(InlineButtonsData.I_UNDERSTAND_SUPPORT.decode())
    )
    
# endregion
