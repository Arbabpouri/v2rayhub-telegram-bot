import time
from telethon import Button
from typing import Iterable, Optional
from enum import IntEnum
from models.channel_model import ChannelModel
from models.v2ray_models import V2rayPlansModel, V2rayServiceModel
from settings.config import ConfigVariableChangable, MESSAGE_TO_ADMIN_SLEEP_TIME

# All Inline Button Data
class InlineButtonsData:
    
    DEPOSIT_PANEL = b"DEPOSIT_PANEL"
    BACK_TO_MY_ACCOUNT = b"BACK_TO_MY_ACCOUNT"
    DEPOSIT_WITH_CARD = b"DEPOSIT_WITH_CARD"
    REFERRAL = b"REFERRAL"
    BOT_STATS = b"BOT_STATS"
    ADMIN_SETTING_PANEL = b"ADMIN_SETTING_PANEL"
    USER_SETTING_PANEL = b"USER_SETTING_PANEL"
    CHANNEL_PANEL = b"CHANNEL_PANEL"
    SEND_PANEL = b"SEND_PANEL"
    CHANGE_CONFIGS = b"CHANGE_CONFIGS"
    ADD_ADMIN = b"ADD_ADMIN"
    DELETE_ADMIN = b"DELETE_ADMIN"
    SHOW_ADMINS = b"SHOW_ADMIN"
    ADD_CHANNEL = b"ADD_CHANNEL"
    DELETE_CHANNEL = b"DELETE_CHANNEL_"
    SEND_TO_USER = b"SEND_TO_USER"
    SEND_TO_USERS = b"SEND_TO_USERS"
    FORWARD_TO_USER = b"FORWARD_TO_USER"
    FORWARD_TO_USERS = b"FORWARD_TO_USERS"
    BAN_USER = b"BAN_USER"
    UNBAN_USER = b"UNBAN_USER"
    SHOW_USER_INFO = b"SHOW_USER_INFO"
    INCREASE_USER_BALANCE = b"INCREASE_USER_BALANCE"
    REDUCE_USER_BALANCE = b"REDUCE_USER_BALANCE"
    CHANGE_REFERRAL_SETTINGS = b"CHANGE_REFERRAL_SETTINGS"
    CHANGE_TEXTS_SETTINGS = b"CHANGE_TEXTS_SETTINGS"
    CHANGE_RULES_TEXT = b"CHANGE_RULES_TEXT"
    CHANGE_HELP_TEXT = b"CHANGE_HELP_TEXT"
    CHANGE_ENTERY_PRIZE = b"CHANGE_ENTERY_PRIZE"
    CHANGE_SUPPORT_CHANNEL = b"CHANGE_SUPPORT_CHANNEL"
    CHANGE_REFERRAL_BONUS = b"CHANGE_REFERRAL_BONUS"
    CHANGE_START_MENU_TEXT = b"CHANGE_START_MENU_TEXT"
    CHANGE_MESSAGE_TO_SUPPORT_TEXT = b"CHANGE_MESSAGE_TO_SUPPORT_TEXT"
    CHANGE_CARD_INFO = b"CHANGE_CARD_INFO"
    CHANGE_TEST_V2RAY_VOLUME = b"CHANGE_TEST_V2RAY_VOLUME"
    CHANGE_TEST_V2RAY_INBOUND = b"CHANGE_TEST_V2RAY_INBOUND"
    CHANGE_TEST_V2RAY_DEADLINE = b"CHANGE_TEST_V2RAY_DEADLINE"
    CHANGE_TEST_V2RAY_LIMIT = b"CHANGE_TEST_V2RAY_LIMIT"
    V2RAY_MANAGMENT = b"V2RAY_MANAGMENT"
    JOINED_IN_CHANNEL = b"JOINED_IN_CHANNEL_"
    BACK_TO_ADMIN = b"BACK_TO_ADMIN"
    BACK_TO_ADMIN_SETTING = b"BACK_TO_ADMIN_SETTING"
    BACK_TO_CONFIGS_SETTING = b"BACK_TO_CONFIGS_SETTING"
    BACK_TO_SHOW_SERVICES = b"BACK_TO_SHOW_SERVICES"
    TEST_V2RAY_SETTING = b"TEST_V2RAY_SETTING"
    CANCEL_ADMIN = b"CANCEL_ADMIN"
    CANCEL_USER = b"CANCEL_USER"
    V2RAY_PLANS_SETTING = b"V2RAY_PLANS_SETTING"
    V2RAY_PLANS_SHOW_DELETE = b"V2RAY_PLANS_SHOW_DELETE"
    ACTIVE_DEACTIVE_BUTTONS_PANEL = b"ACTIVE_DEACTIVE_BUTTONS_PANEL"
    RULES = b"RULES"
    ADD_V2RAY_PLAN = b"ADD_V2RAY_PLAN"
    DELETE_V2RAY_PLAN = b"DELETE_V2RAY_PLAN_"
    ACC_FACTOR = b"ACC_FACTOR_"
    REJECT_FACTOR = b"REJECT_FACTOR_"
    SHOW_V2RAY_PLANS = b"SHOW_V2RAY_PLANS_"
    ACTIVE_DEACTIVE_TEST_V2RAY = b"ACTIVE_DEACTIVE_TEST_V2RAY"
    ACTIVE_DEACTIVE_SELL_SERVICE = b"ACTIVE_DEACTIVE_SELL_SERVICE"
    ACTIVE_DEACTIVE_DEPOSIT_CARD = b"ACTIVE_DEACTIVE_DEPOSIT_CARD"
    BACK_TO_BUY_PLANS = b"BACK_TO_BUY_PLANS"
    BUY_V2RAY_SERVICE = b"BUY_V2RAY_SERVICE_"
    ACC_BUY_V2RAY_SERVICE = b"ACC_BUY_V2RAY_SERVICE_"
    SELECT_V2RAY_SERVICE = b"SELECT_V2RAY_SERVICE_"
    EXTENSION_SERVICE = b"EXTENSION_SERVICE_"
    SELECT_PLAN_EXTENSION_SERVICE = b"SELECT_PLAN_EXTENSION_SERVICE_"
    ACC_EXTENSION_V2RAY_SERVICE = b"ACC_EXTENSION_V2RAY_SERVICE_"
    CHANGE_URL_V2RAY_SERVICE = b"CHANGE_URL_V2RAY_SERVICE_"
    HELP_MANAGE_V2RAY_SERVICE = b"HELP_MANAGE_V2RAY_SERVICE_"
    DELETE_V2RAY_SERVICE = b"DELETE_V2RAY_SERVICE_"
    ACC_DELETE_V2RAY_SERVICE = b"ACC_DELETE_V2RAY_SERVICE"
    GET_V2RAY_SERVICE_QRCODE = b"GET_V2RAY_SERVICE_QRCODE_"
    CHANGE_V2RAY_SERVICE_NAME = b"CHANGE_V2RAY_SERVICE_NAME_"
    V2RAY_SERVICE_SETTING_PANEL = b"V2RAY_SERVICE_SETTING_PANEL_"
    SHOW_FACTORS = b"SHOW_FACTORS_"
    I_UNDERSTAND_SUPPORT = b"I_UNDERSTAND_SUPPORT"
    
    i_understand_support = lambda timestamp: f"{InlineButtonsData.I_UNDERSTAND_SUPPORT.decode()}{timestamp}".encode()
    show_factors = lambda number: f"{InlineButtonsData.SHOW_FACTORS.decode()}{number}".encode()
    v2ray_service_setting_panel = lambda service_id: f"{InlineButtonsData.V2RAY_SERVICE_SETTING_PANEL.decode()}{service_id}".encode()
    change_v2ray_service_name = lambda service_id: f"{InlineButtonsData.CHANGE_V2RAY_SERVICE_NAME.decode()}{service_id}".encode()
    help_manage_v2ray_service = lambda service_id: f"{InlineButtonsData.HELP_MANAGE_V2RAY_SERVICE.decode()}{service_id}".encode()
    change_url_v2ray_service = lambda service_id: f"{InlineButtonsData.CHANGE_URL_V2RAY_SERVICE.decode()}{service_id}".encode()
    get_v2ray_service_qrcode = lambda service_id: f"{InlineButtonsData.GET_V2RAY_SERVICE_QRCODE.decode()}{service_id}".encode()
    acc_delete_v2ray_service = lambda service_id: f"{InlineButtonsData.ACC_DELETE_V2RAY_SERVICE.decode()}{service_id}".encode()
    delete_v2ray_service = lambda service_id: f"{InlineButtonsData.DELETE_V2RAY_SERVICE.decode()}{service_id}".encode()
    acc_extension_v2ray_service = lambda service_id, plan_id: f"{InlineButtonsData.ACC_EXTENSION_V2RAY_SERVICE.decode()}{service_id}_{plan_id}".encode()
    select_plan_extension_service = lambda service_id, plan_id: f"{InlineButtonsData.SELECT_PLAN_EXTENSION_SERVICE.decode()}{service_id}_{plan_id}".encode()
    extension_service = lambda service_id: f"{InlineButtonsData.EXTENSION_SERVICE.decode()}{service_id}".encode()
    select_v2ray_service = lambda service_id: f"{InlineButtonsData.SELECT_V2RAY_SERVICE.decode()}{service_id}".encode()
    acc_buy_v2ray_service = lambda plan_id: f"{InlineButtonsData.ACC_BUY_V2RAY_SERVICE.decode()}{plan_id}".encode()
    buy_v2ray_service = lambda plan_id: f"{InlineButtonsData.BUY_V2RAY_SERVICE.decode()}{plan_id}".encode()
    show_v2ray_plans = lambda plan_id: f"{InlineButtonsData.SHOW_V2RAY_PLANS.decode()}{plan_id}".encode()
    delete_v2ray_plan = lambda plan_id: f"{InlineButtonsData.DELETE_V2RAY_PLAN.decode()}{plan_id}".encode()
    acc_factor = lambda factor_id: f"{InlineButtonsData.ACC_FACTOR.decode()}{factor_id}".encode()
    reject_factor = lambda factor_id: f"{InlineButtonsData.REJECT_FACTOR.decode()}{factor_id}".encode()
    delete_channel = lambda channel_id: f"{InlineButtonsData.DELETE_CHANNEL.decode()}{channel_id}".encode()
    joined_in_channel = lambda user_id: f"{InlineButtonsData.JOINED_IN_CHANNEL.decode()}{user_id}".encode()
    

# All Inline Button Text
class InlineButtonString:
    SHOW_SERVICE = "⚙️ اطلاعات سرویس"
    RULES = "⚖️ قوانین"
    DEPOSIT_WITH_CARD = "💳 کارت به کارت"
    REFERRAL = "• 👤 دعوت دوستان"
    BOT_STATS = "👥|امار ربات|👥"
    ADMIN_SETTING_PANEL = "👨🏻‍💻|مدیریت ادمین|🧑🏻‍💻"
    USER_SETTING_PANEL = "👀|مدیریت کاربران|👀"
    CHANNEL_PANEL = "🔐|مدیریت کانال ها|🔐"
    SEND_PANEL = "📨|بخش ارسال|📨"
    CHANGE_CONFIGS = "⚙️|تنظیمات|⚙️"
    ADD_ADMIN = "➕| افزودن ادمین"
    DELETE_ADMIN = "➖| حذف ادمین"
    SHOW_ADMINS = "👁| مشاهده ادمین ها"
    ADD_CHANNEL = "➕| افزودن کانال"
    DELETE_CHANNEL = "➖| حذف کانال"
    SEND_TO_USER = "📩|پیام به کاربر|👤"
    SEND_TO_USERS = "📩|پیام به کاربران|👥"
    FORWARD_TO_USER = "⏩|فوروارد به کاربر|👤"
    FORWARD_TO_USERS = "⏩|فوروارد به کاربران|👥"
    BAN_USER = "❌| بن کردن کاربر"
    UNBAN_USER = "✅|  انبن کردن کاربر"
    SHOW_USER_INFO = "👀| مشخصات کاربر"
    INCREASE_USER_BALANCE = "🔋 | افزایش موجودی کاربر"
    REDUCE_USER_BALANCE = "🪫 | کاهش موجودی کاربر"
    CHANGE_REFERRAL_SETTINGS = "📌 | تنظیمات زیرمجموعه گیری"
    CHANGE_TEXTS_SETTINGS = "📌 | تنظیمات متن ها"
    CHANGE_RULES_TEXT = "⚙️| تغییر متن قوانین"
    CHANGE_HELP_TEXT = "⚙️| تغییر متن راهنما"
    CHANGE_ENTERY_PRIZE = "⚙️| تغییر هدیه استارت"
    CHANGE_SUPPORT_CHANNEL = "⚙️| تغییر کانال اعتماد"
    CHANGE_REFERRAL_BONUS = "⚙️| تغییر هزینه زیرمجموعه"
    CHANGE_START_MENU_TEXT = "⚙️| تغییر متن شروع"
    CHANGE_CARD_INFO = "⚙️| تغییر اطلاعات کارت"
    CHANGE_MESSAGE_TO_SUPPORT_TEXT = "⚙️| تغییر متن پشتیبانی"
    CHANGE_INBOUND = "⚙️| تغییر اینباند"
    CHANGE_VLUME = "⚙️| تغییر حجم"
    CHANGE_DEADLINE = "⚙️| تغییر مهلت"
    CHANGE_LIMIT = "⚙️| تغییر محدودیت"
    TEST_V2RAY_SETTING = "📌 | تنظیمات کانفیگ تست"
    V2RAY_MANAGMENT = "⚡|مدیریت V2Ray|⚡"
    JOINED_IN_CHANNEL = "تایید عضویت ✅"
    I_UNDERSTAND = "✅ متوجه شدم  ـ  پیام به پشتیبانی"
    BACK = "🏠 بازگشت"
    ACC = "✅ تایید"
    REJECT = "❌ رد"
    PLANS_SETTING = "📌 | تنظیمات سرویس ها"
    ADD_PLAN = "➕ | افزودن پلن V2Ray"
    PLANS_SHOW_DELETE = "⚠ | نمایش و حذف سرویس ها"
    DELETE_PLAN = "❌ | حذف پلن"
    UNLIMITED = "🔥 بدون محدودیت (نامحدود)"
    EXTENSION_SERVICE = "• 🛒 تمدید سرویس"
    DELETE_V2RAY_SERVICE = "🗑 حذف سرویس"
    CHANGE_URL_V2RAY_SERVICE = "♻️ تغییر لینک"
    HELP_MANAGE_V2RAY_SERVICE = "🔖 راهنما"
    HELP_CONNECT_C2RAY_SERVICE = "• 💡راهنمای اتصال"
    GET_SERVICE_QRCODE = "◽️ دریافت QR کد"
    CHANGE_V2RAY_SERVICE_NAME = "📝 تغییر نام"
    ACTIVE_DEACTIVE_BUTTONS_PANEL = "📌 | فعال/غیرفعال کردن بخش ها"
    V2RAY_SERVICE_SETTING_PANEL = "• ⚙️ تنظیمات سرویس"
    NEXT_PAGE = "➡️ صفحه بعد"
    BACK_PAGE = "صفحه قبل ⬅️"
    REFERRAL = "• 👤 دعوت دوستان"
    SHOW_FACTORS = "📁 تاریخچه پرداخت ها"
    ACTIVE_DEACTIVE_TEST_V2RAY = lambda is_active:  f"🦠 تست v2ray {'✅' if is_active else '❌'}"
    ACTIVE_DEACTIVE_SELL_SERVICE = lambda is_active:  f"🛍 فروش سرویس {'✅' if is_active else '❌'}"
    ACTIVE_DEACTIVE_DEPOSIT_CARD = lambda is_active:  f"💳 شارژ حساب با کارت {'✅' if is_active else '❌'}"
            
            
    @staticmethod
    def show_service(service: V2rayServiceModel) -> str:
        text = "📦 "
        text += f"{service.service_volume} گیگ  |  " if service.service_volume else "  نامحدود♾️|  "
        text += service.service_name

        return text


# all backs enum, using for InlineButtons.back_to
class BackToEnum(IntEnum):
    ADMIN_PANEL = 0
    ADMIN_SETTING = 1
    BOT_SETTINGS_PANEL = 2
    V2RAY_MANAGMENT_PANEL = 3
    V2RAY_PLANS_SETTING = 4
    BUY_PLANS = 5
    SHOW_SERVICES = 6
    MY_ACCOUNT = 7
    

# All Inline Button
class InlineButtons:
    
    @staticmethod
    async def channels_panel(channels: Iterable[ChannelModel]):
        
        buttons = []
        
        for channel in channels:
            buttons.append(
                (
                    Button.inline(text=InlineButtonString.DELETE_CHANNEL, data=InlineButtonsData.delete_channel(channel.channel_id)),
                    Button.url(text=channel.channel_name, url=channel.channel_url),
                )
            )

        buttons.append(
            (
                Button.inline(text=InlineButtonString.ADD_CHANNEL, data=InlineButtonsData.ADD_CHANNEL),
            )
        )
        
        buttons.append(
            (
                InlineButtons.back_to(BackToEnum.ADMIN_PANEL),
            )
        )
        return buttons

    @staticmethod
    def check_joined(user_id: int | None = None):
        return Button.inline(text=InlineButtonString.JOINED_IN_CHANNEL, data=InlineButtonsData.joined_in_channel(user_id))
        
    @staticmethod
    def back_to(back_to: BackToEnum | bytes):
        
        match (back_to):
            
            case BackToEnum.ADMIN_PANEL:
                text = InlineButtonString.BACK
                data = InlineButtonsData.BACK_TO_ADMIN
                
            case BackToEnum.ADMIN_SETTING:
                text = InlineButtonString.BACK
                data = InlineButtonsData.BACK_TO_ADMIN_SETTING
            
            case BackToEnum.BOT_SETTINGS_PANEL:
                text = InlineButtonString.BACK
                data = InlineButtonsData.BACK_TO_CONFIGS_SETTING
            
            case BackToEnum.V2RAY_MANAGMENT_PANEL:
                text = InlineButtonString.BACK
                data = InlineButtonsData.V2RAY_MANAGMENT
            
            case BackToEnum.V2RAY_PLANS_SETTING:
                text = InlineButtonString.BACK
                data = InlineButtonsData.V2RAY_PLANS_SETTING
                
            case BackToEnum.BUY_PLANS:
                text = InlineButtonString.BACK
                data = InlineButtonsData.BACK_TO_BUY_PLANS
            
            case BackToEnum.SHOW_SERVICES:
                text = InlineButtonString.BACK
                data = InlineButtonsData.BACK_TO_SHOW_SERVICES
            
            case BackToEnum.MY_ACCOUNT:
                text = InlineButtonString.BACK
                data = InlineButtonsData.BACK_TO_MY_ACCOUNT
            
            case _:
                text = InlineButtonString.BACK
                data = back_to
                
        return Button.inline(text=text, data=data)

    @staticmethod
    def acc_reject_factor(factor_id: int):
        return (
            Button.inline(text=InlineButtonString.ACC, data=InlineButtonsData.acc_factor(factor_id)),
            Button.inline(text=InlineButtonString.REJECT, data=InlineButtonsData.reject_factor(factor_id)),
        )

    @staticmethod
    def show_delete_v2ray_plans(plans: Iterable[V2rayPlansModel]):
        
        buttons = []
        
        for plan in plans:
            buttons.append(
                (
                    Button.inline(text=plan.plan_name, data=InlineButtonsData.show_v2ray_plans(plan_id=plan.id)),
                    Button.inline(text=InlineButtonString.DELETE_PLAN, data=InlineButtonsData.delete_v2ray_plan(plan.id)),
                )
            )
        
        buttons.append(
            (
                InlineButtons.back_to(BackToEnum.V2RAY_PLANS_SETTING),
            )
        )
        return buttons
    
    @staticmethod
    def show_v2ray_plans(plans: Iterable[V2rayPlansModel]):
        
        buttons = []
        
        for plan in plans:
            buttons.append(
                (
                    Button.inline(text=plan.plan_name, data=InlineButtonsData.buy_v2ray_service(plan_id=plan.id)),
                )
            )
        
        return buttons
    
    @staticmethod
    def active_deactive_buttons():
        return (
            (
            Button.inline(
                text=InlineButtonString.ACTIVE_DEACTIVE_TEST_V2RAY(ConfigVariableChangable.ACTIVE_DEACTIVE_TEST_V2RAY),
                data=InlineButtonsData.ACTIVE_DEACTIVE_TEST_V2RAY
            ),
        ),
        (
            Button.inline(
                text=InlineButtonString.ACTIVE_DEACTIVE_SELL_SERVICE(ConfigVariableChangable.ACTIVE_DEACTIVE_SELL_SERVICE),
                data=InlineButtonsData.ACTIVE_DEACTIVE_SELL_SERVICE
            ),
        ),
        (
            Button.inline(
                text=InlineButtonString.ACTIVE_DEACTIVE_DEPOSIT_CARD(ConfigVariableChangable.ACTIVE_DEACTIVE_DEPOSIT_CARD),
                data=InlineButtonsData.ACTIVE_DEACTIVE_DEPOSIT_CARD
            ),
        ),
        (
            InlineButtons.back_to(BackToEnum.BOT_SETTINGS_PANEL),
        ),
    )

    @staticmethod
    def buy_plan_buttons(plan_id: int):
        return (
            (
                Button.inline(text=InlineButtonString.ACC, data=InlineButtonsData.acc_buy_v2ray_service(plan_id=plan_id)),
            ),
            (
                InlineButtons.back_to(BackToEnum.BUY_PLANS),
            ),
        )

    @staticmethod
    def show_services(services: Iterable[V2rayServiceModel]):
        buttons = []
        
        for service in services:
            buttons.append(
                (
                    Button.inline(text=InlineButtonString.show_service(service=service), data=InlineButtonsData.select_v2ray_service(service.id)),
                )
            )
        
        return buttons

    @staticmethod
    def service_works(service: V2rayServiceModel):
        
        return (
            (
                Button.url(text=InlineButtonString.HELP_CONNECT_C2RAY_SERVICE, url="https://t.me/KobsKobs"),
            ),
            (
                Button.inline(text=InlineButtonString.V2RAY_SERVICE_SETTING_PANEL, data=InlineButtonsData.v2ray_service_setting_panel(service.id)),
                Button.inline(text=InlineButtonString.EXTENSION_SERVICE, data=InlineButtonsData.extension_service(service.id)),
            ),
            (
                InlineButtons.back_to(BackToEnum.SHOW_SERVICES),
            ),
        )

    @staticmethod
    def v2ray_service_settings(service: V2rayServiceModel):
        return (
            (
                Button.inline(text=InlineButtonString.CHANGE_URL_V2RAY_SERVICE, data=InlineButtonsData.change_url_v2ray_service(service.id)),
                Button.inline(text=InlineButtonString.GET_SERVICE_QRCODE, data=InlineButtonsData.get_v2ray_service_qrcode(service.id)),
            ),
            (
                Button.inline(text=InlineButtonString.DELETE_V2RAY_SERVICE, data=InlineButtonsData.delete_v2ray_service(service.id)),
                Button.inline(text=InlineButtonString.CHANGE_V2RAY_SERVICE_NAME, data=InlineButtonsData.change_v2ray_service_name(service.id)),
            ),
            (
                InlineButtons.back_to(InlineButtonsData.select_v2ray_service(service.id)),
                Button.inline(text=InlineButtonString.HELP_MANAGE_V2RAY_SERVICE, data=InlineButtonsData.help_manage_v2ray_service(service.id)),
            ),
        )

    @staticmethod
    def show_plans_extension_service(plans: Iterable[V2rayPlansModel], service_id: int):
        buttons = []
        
        for plan in plans:
            buttons.append(
                (
                    Button.inline(
                        text=plan.plan_name, 
                        data=InlineButtonsData.select_plan_extension_service(service_id=service_id, plan_id=plan.id)
                    ),
                )
            )
        
        buttons.append(
            (
                InlineButtons.back_to(BackToEnum.SHOW_SERVICES),
            ),
        )
        
        return buttons
        
    @staticmethod
    def acc_extension_v2ray_service(service_id: int, plan_id: int):
        return (
            (
                Button.inline(
                    text=InlineButtonString.ACC, 
                    data=InlineButtonsData.acc_extension_v2ray_service(service_id=service_id, plan_id=plan_id)
                ),
            ),
            (
                InlineButtons.back_to(BackToEnum.SHOW_SERVICES),  
            ),
        )

    @staticmethod
    def acc_delete_v2ray_service(service_id: int):
        return (
            (
                Button.inline(text=InlineButtonString.ACC, data=InlineButtonsData.acc_delete_v2ray_service(service_id=service_id)),
            ),
            (
                InlineButtons.back_to(BackToEnum.SHOW_SERVICES),
            ),
        )

    @staticmethod
    def service_v2ray_created(service: V2rayServiceModel):
        return (
            (
                Button.inline(text=InlineButtonString.SHOW_SERVICE, data=InlineButtonsData.select_v2ray_service(service.id)),
            ),
        )

    @staticmethod
    def show_factors_buttons(number: int, end: Optional[bool] = False):
        
        buttons = []
        back_next_buttons = []
        
        if number > 1:
            back_next_buttons.append(
                Button.inline(text=InlineButtonString.BACK_PAGE, data=InlineButtonsData.show_factors(number - 1))
            )
        
        if not end:
            back_next_buttons.append(
                Button.inline(text=InlineButtonString.NEXT_PAGE, data=InlineButtonsData.show_factors(number + 1)),    
            )
        
        if back_next_buttons:
            buttons.append(back_next_buttons)
            
        buttons.append([InlineButtons.back_to(BackToEnum.MY_ACCOUNT)])
                
        return buttons
        
    @staticmethod
    def message_to_support_acc_rules():
        return (
            (
                Button.inline(
                    text=InlineButtonString.I_UNDERSTAND, 
                    data=InlineButtonsData.i_understand_support(int(time.time()) + MESSAGE_TO_ADMIN_SLEEP_TIME)
                ),
            ),
        )


    ADMIN_PANEL = (
        (
            Button.inline(text=InlineButtonString.BOT_STATS, data=InlineButtonsData.BOT_STATS),
        ),
        (
            Button.inline(text=InlineButtonString.ADMIN_SETTING_PANEL, data=InlineButtonsData.ADMIN_SETTING_PANEL),
            Button.inline(text=InlineButtonString.USER_SETTING_PANEL, data=InlineButtonsData.USER_SETTING_PANEL)
        ),
        (
            Button.inline(text=InlineButtonString.SEND_PANEL, data=InlineButtonsData.SEND_PANEL),
            Button.inline(text=InlineButtonString.CHANNEL_PANEL, data=InlineButtonsData.CHANNEL_PANEL)
        ),
        (
            Button.inline(text=InlineButtonString.V2RAY_MANAGMENT, data=InlineButtonsData.V2RAY_MANAGMENT),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_CONFIGS, data=InlineButtonsData.CHANGE_CONFIGS),
        ),
    )

    ADMIN_SETTING = (
        (
            Button.inline(text=InlineButtonString.ADD_ADMIN, data=InlineButtonsData.ADD_ADMIN),
            Button.inline(text=InlineButtonString.DELETE_ADMIN, data=InlineButtonsData.DELETE_ADMIN)
        ),
        (
            Button.inline(text=InlineButtonString.SHOW_ADMINS, data=InlineButtonsData.SHOW_ADMINS),
        ),
        (
            back_to(back_to=BackToEnum.ADMIN_PANEL),
        )
    )

    USER_SETTING = (
        (
            Button.inline(text=InlineButtonString.BAN_USER, data=InlineButtonsData.BAN_USER),
            Button.inline(text=InlineButtonString.UNBAN_USER, data=InlineButtonsData.UNBAN_USER),
        ),
        (
            Button.inline(text=InlineButtonString.SHOW_USER_INFO, data=InlineButtonsData.SHOW_USER_INFO),
        ),
        (
            Button.inline(text=InlineButtonString.INCREASE_USER_BALANCE, data=InlineButtonsData.INCREASE_USER_BALANCE),
            Button.inline(text=InlineButtonString.REDUCE_USER_BALANCE, data=InlineButtonsData.REDUCE_USER_BALANCE),
        ),
        (
            back_to(back_to=BackToEnum.ADMIN_PANEL),
        )
    )

    SEND_PANEL = (
        (
            Button.inline(text=InlineButtonString.SEND_TO_USER, data=InlineButtonsData.SEND_TO_USER),
            Button.inline(text=InlineButtonString.SEND_TO_USERS, data=InlineButtonsData.SEND_TO_USERS)
        ),
        (
            Button.inline(text=InlineButtonString.FORWARD_TO_USER, data=InlineButtonsData.FORWARD_TO_USER),
            Button.inline(text=InlineButtonString.FORWARD_TO_USERS, data=InlineButtonsData.FORWARD_TO_USERS)
        ),
        (
            back_to(back_to=BackToEnum.ADMIN_PANEL),
        )
    )

    CONFIGS_PANEL = (
        (
            Button.inline(text=InlineButtonString.CHANGE_TEXTS_SETTINGS, data=InlineButtonsData.CHANGE_TEXTS_SETTINGS),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_REFERRAL_SETTINGS, data=InlineButtonsData.CHANGE_REFERRAL_SETTINGS),
        ),
        (
            Button.inline(text=InlineButtonString.ACTIVE_DEACTIVE_BUTTONS_PANEL, data=InlineButtonsData.ACTIVE_DEACTIVE_BUTTONS_PANEL),
        ),
        (
            back_to(back_to=BackToEnum.ADMIN_PANEL),
        ),
    )

    CHANGE_REFERRAL_SETTINGS = (
        (
            Button.inline(text=InlineButtonString.CHANGE_ENTERY_PRIZE, data=InlineButtonsData.CHANGE_ENTERY_PRIZE),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_REFERRAL_BONUS, data=InlineButtonsData.CHANGE_REFERRAL_BONUS),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_SUPPORT_CHANNEL, data=InlineButtonsData.CHANGE_SUPPORT_CHANNEL),
        ),
        (
            back_to(back_to=BackToEnum.BOT_SETTINGS_PANEL),
        )
    )
    
    CHANGE_TEXTS_SETTINGS = (
        (
            Button.inline(text=InlineButtonString.CHANGE_START_MENU_TEXT, data=InlineButtonsData.CHANGE_START_MENU_TEXT),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_RULES_TEXT, data=InlineButtonsData.CHANGE_RULES_TEXT),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_HELP_TEXT, data=InlineButtonsData.CHANGE_HELP_TEXT),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_MESSAGE_TO_SUPPORT_TEXT, data=InlineButtonsData.CHANGE_MESSAGE_TO_SUPPORT_TEXT),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_CARD_INFO, data=InlineButtonsData.CHANGE_CARD_INFO),
        ),
        (
            back_to(back_to=BackToEnum.BOT_SETTINGS_PANEL),
        ),
        
    )

    V2RAY_MANAGMENT = (
        (
            Button.inline(text=InlineButtonString.TEST_V2RAY_SETTING, data=InlineButtonsData.TEST_V2RAY_SETTING),
        ),
        (
            Button.inline(text=InlineButtonString.PLANS_SETTING, data=InlineButtonsData.V2RAY_PLANS_SETTING),
        ),
        (
            back_to(back_to=BackToEnum.ADMIN_PANEL),
        ),
    )
    
    V2RAY_PLANS_SETTING = (
        (
            Button.inline(text=InlineButtonString.ADD_PLAN, data=InlineButtonsData.ADD_V2RAY_PLAN),
        ),
        (
            Button.inline(text=InlineButtonString.PLANS_SHOW_DELETE, data=InlineButtonsData.V2RAY_PLANS_SHOW_DELETE),
        ),
        (
            back_to(back_to=BackToEnum.V2RAY_MANAGMENT_PANEL),
        ),
    )

    TEST_V2RAY_SETTING = (
        (
            Button.inline(text=InlineButtonString.CHANGE_VLUME, data=InlineButtonsData.CHANGE_TEST_V2RAY_VOLUME),
            Button.inline(text=InlineButtonString.CHANGE_INBOUND, data=InlineButtonsData.CHANGE_TEST_V2RAY_INBOUND),
        ),
        (
            Button.inline(text=InlineButtonString.CHANGE_DEADLINE, data=InlineButtonsData.CHANGE_TEST_V2RAY_DEADLINE),
            Button.inline(text=InlineButtonString.CHANGE_LIMIT, data=InlineButtonsData.CHANGE_TEST_V2RAY_LIMIT),
        ),
        (
            back_to(back_to=BackToEnum.V2RAY_MANAGMENT_PANEL),
        ),
    )
    
    CANCEL_ADMIN = (
        Button.inline(text=InlineButtonString.BACK, data=InlineButtonsData.CANCEL_ADMIN),
    )
  
    CANCEL_USER = (
        Button.inline(text=InlineButtonString.BACK, data=InlineButtonsData.CANCEL_USER),
    )

    RULES = (
        (
            Button.inline(text=InlineButtonString.RULES, data=InlineButtonsData.RULES),
        )
    )

    DEPOSIT_PLAN = (
        (
            Button.inline(text=InlineButtonString.DEPOSIT_WITH_CARD, data=InlineButtonsData.DEPOSIT_WITH_CARD),
        ),
        (
            Button.inline(text=InlineButtonString.REFERRAL, data=InlineButtonsData.REFERRAL),
        ),
    )

    MY_ACCOUNT_PANEL = (
        (
            Button.inline(text=InlineButtonString.REFERRAL, data=InlineButtonsData.REFERRAL),
        ),
        (
            Button.inline(text=InlineButtonString.SHOW_FACTORS, data=InlineButtonsData.show_factors(1)),
        ),
    )
