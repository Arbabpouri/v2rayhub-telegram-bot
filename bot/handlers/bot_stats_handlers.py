# region imports

from telethon.events import CallbackQuery, StopPropagation
from sqlalchemy import func
from datetime import datetime, timedelta
from buttons.inline_buttons import InlineButtonsData, InlineButtons, BackToEnum
from settings.strings import bot_stats
from functions.filters_functions import filter_admin_move
from settings.client import client
from settings.database import SessionLocal, UserModel, ChannelModel, V2rayServiceModel, DepositModel

# endregion


# region CallbackQuery Handlers

# CallbackQuery handler, show bot stats
@client.on(event=CallbackQuery(data=InlineButtonsData.BOT_STATS, func=filter_admin_move))
async def bot_status(event: CallbackQuery.Event) -> None:
    
    try:
        
        with SessionLocal() as session:
            
            from sqlalchemy.orm import aliased
            Referral = aliased(UserModel)  # نام مستعار برای join با جدول users دوم (زیرمجموعه‌ها)

            best_users = (
                session.query(UserModel)
                .outerjoin(UserModel.factors)
                .outerjoin(Referral, Referral.invited_by == UserModel.user_id)
                .group_by(UserModel.user_id)
                .order_by(
                    func.count(DepositModel.factor_id).desc(),
                    func.count(Referral.user_id).desc()
                )
                .limit(10)
                .all()
            )
            
            best_users = [user.user_id for user in best_users]
                
            services = session.query(V2rayServiceModel)
            today = datetime.now().date()
            yesterday = today - timedelta(days=1)
            last_week = today - timedelta(weeks=1)
            last_month = today - timedelta(days=30)
                        
            await event.edit(
                bot_stats(
                    users=session.query(UserModel).count(),
                    best_users=best_users,
                    channels=session.query(ChannelModel).count(),
                    sell_v2ray_service_today=services.filter(func.date(V2rayServiceModel.service_created_time) == today, V2rayServiceModel.is_test_service ==  False).count(),
                    sell_v2ray_service_yesterday=services.filter(func.date(V2rayServiceModel.service_created_time) == yesterday, V2rayServiceModel.is_test_service ==  False).count(),
                    sell_v2ray_service_last_week=services.filter(func.date(V2rayServiceModel.service_created_time).between(last_week, today), V2rayServiceModel.is_test_service ==  False).count(),
                    sell_v2ray_service_last_month=services.filter(func.date(V2rayServiceModel.service_created_time).between(last_month, today), V2rayServiceModel.is_test_service ==  False).count(),
                    v2ray_test_today=services.filter(func.date(V2rayServiceModel.service_created_time) == today, V2rayServiceModel.is_test_service ==  True).count(),
                    v2ray_test_yesterday=services.filter(func.date(V2rayServiceModel.service_created_time) == yesterday, V2rayServiceModel.is_test_service ==  True).count(),
                    v2ray_test_last_week=services.filter(func.date(V2rayServiceModel.service_created_time).between(last_week, today), V2rayServiceModel.is_test_service ==  True).count(),
                    v2ray_test_last_month=services.filter(func.date(V2rayServiceModel.service_created_time).between(last_month, today), V2rayServiceModel.is_test_service ==  True).count()
                ),
                buttons=InlineButtons.back_to(BackToEnum.ADMIN_PANEL)
            )
            
    except Exception as e:
        print(e)    
        raise e
        
    finally:
        raise StopPropagation

# endregion


# region NewMessage Handlers

# endregion
