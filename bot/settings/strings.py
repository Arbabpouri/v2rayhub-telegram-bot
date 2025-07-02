from typing import Iterable
from models.channel_model import ChannelModel
from models.deposit_model import DepositModel
from models.user_model import UserModel
from models.v2ray_models import V2rayPlansModel, V2rayServiceModel
from settings.config import BOT_USERNAME, ConfigVariableChangable

class DepositModel(): ...

# region functions

def bot_stats(
    users: int, 
    channels: int,
    best_users: Iterable[int],
    sell_v2ray_service_today: int,
    sell_v2ray_service_yesterday: int,
    sell_v2ray_service_last_week: int,
    sell_v2ray_service_last_month: int,
    v2ray_test_today: int,
    v2ray_test_yesterday: int,
    v2ray_test_last_week: int,
    v2ray_test_last_month: int,    
    ) -> str:
    
    best_users_str = [f'{i}__{user}__\n' for i, user in enumerate(best_users)]
    best_users_str = "\n".join(best_users_str) 
    
    return (
        f"**🫂 | تعداد کاربران : {users} .\n"
        f"🔐 | تعداد کانال های قفل شده : {channels} .\n\n"
        
        "#برترین_کاربران 👇\n\n"
        f"{best_users_str}\n\n"
        
        "-----------------------\n"        
        "#آمار_فروش 👇\n\n"
        
        f"🛒 | تعداد فروش سرویس v2ray در امروز {sell_v2ray_service_today} عدد .\n"
        f"🛒 | تعداد فروش سرویس v2ray در دیروز {sell_v2ray_service_yesterday} عدد .\n"
        f"🛒 | تعداد فروش سرویس v2ray در هفته گذشته {sell_v2ray_service_last_week} عدد .\n"
        f"🛒 | تعداد فروش سرویس v2ray در ماه گذشته {sell_v2ray_service_last_month} عدد .\n\n"
        
        "-----------------------\n" 
        "#آمار_تست_داده_شده 👇\n\n"
        
        f"🦠 | تعداد کانفیگ تست داده شده در امروز {v2ray_test_today} عدد .\n"
        f"🦠 | تعداد کانفیگ تست داده شده در دیروز {v2ray_test_yesterday} عدد .\n"
        f"🦠 | تعداد کانفیگ تست داده شده در هفته گذشته {v2ray_test_last_week} عدد .\n"
        f"🦠 | تعداد کانفیگ تست داده شده در ماه گذشته {v2ray_test_last_month} عدد .\n**"
    )

def my_account(user: UserModel) -> str:
    return (
        f"🔢 شناسه عددی : <code>{user.user_id}</code>\n\n"
        f"💳 موجودی شما : {user.balance:,} تومان\n\n"
        f"👥 تعداد زیر مجموعه های شما : {len(user.user_referrals)}"
    )

def referral_banner(user_id: int) -> str:
    return (
        "زیر مجموعه بگیر و پیشرفت کن ⚡👽\n\n"

        "💰 با دعوت کردن دوستات هم تو جایزه بگیر هم اون\n\n"

        f"🎁 به کاربرای جدید هم {ConfigVariableChangable.ENTRY_PRIZE:,} تومان هدیه خوش آمدگویی میده از دستش نده 🥳👇\n\n"

        f"https://t.me/{BOT_USERNAME}/?start={user_id}"
    )

def referral_reply(user: UserModel) -> str:
    return (
        f"⚠️ بنر بالا را برای دوستانتان ارسال کنید و به ازای هر شخصی که با لینک شما در ربات عضو شود {ConfigVariableChangable.REFERRAL_BONUS:,} تومان اعتبار هدیه دریافت خواهید کرد.\n\n"

        f"👥 تعداد زیرمجموعه شما: {len(user.user_referrals)}"
    )

def show_admins(admins: Iterable[UserModel]) -> str:
    message = "👥 ادمین ها : \n\n"
    for index, admin in enumerate(admins):
        message += f"👤 <b>{index}</b> - <code>{admin.user_id}</code> \n"

    return message

def message_sended(success_num: int) -> str:
    return f"👥 پیام شما با موفقیت برای {success_num} نفر ارسال شد"

def channel_deleted(channel: ChannelModel) -> str:
    return (
        "📌 کانال به مشخصات زیر به خاطر حذف ربات از ادمین ها دیلیت شد\n\n"
        f"🔸 id : {channel.channel_id}\n"
        f"🔸 title : {channel.channel_name}\n"
        f"🔸 url : {channel.channel_url}\n"
    )

def referral_bonus(invited_user_id: int, amount: int) -> str:
    return (
        f"💰 کاربر عزیز شما زیر مجموعه جدید گرفتید به ایدی <code>{invited_user_id}</code> و مقدار {amount:,} به شما داده شد"
    )

def user_info(user: UserModel) -> str:
    return (
        f"📌 کاربر با ایدی عددی : {user.user_id}\n"
        f"💰 موجودی : {user.balance}\n"
        f"⛓ تعداد زیر مجموعه : {len(user.users_referrals)}"
    )

def increase_user_balance(value: float | int) -> str:
    return f"🎈 کاربر گرامی مقدار {value:,} تومان توسط ادمین به حساب شما اضافه شد"

def reduce_user_balance(value: float | int) -> str:
    return f"🎋 کاربر گرامی مقدار {value:,} تومان توسط ادمین از حساب شما کسر شد"

def factor_geted(factor_id: str) -> str:
    return (
        "♻ فاکتور شما دریافت شد\n"
        f"🆔 شناسه پرداخت شما : __{factor_id}__\n"
        "⌛ لطفا تا تایید یا رد توسط ادمین منتظر بمانید و در صورت پاسخ نگرفتن تا 24 ساعت, به پشتیبان اطلاع بدهید"
    )
    
def send_factor_to_admin(factor: DepositModel) -> str:
    text = (
        "📌 فاکتور پرداخت\n\n"
        
        f"**👤 Name :** [{factor.account_name}](tg://user?id={factor.user_id})\n"
        f"**🆔 UserName :** {factor.username}\n"
        f"**💰 Amount :** {factor.amount:,}\n"
        f"**📅 DateTime :** {factor.datetime}\n\n"
    )
    
    if factor.status is True:
        text += (
            "**🗿 Status :** Accepted ✅\n"
            f"**👨‍💻 Accepted By Admin With User ID : ** __{factor.acc_or_reject_by_user_id}__"
        )
    elif factor.status is False:
        text += (
            "**👿 Status :** Rejected ❌\n"
            f"**👨‍💻 Rejected By Admin With User ID : ** __{factor.acc_or_reject_by_user_id}__"
        )
    else:
        text += (
            "**🥶 Status :** Unknown 👽"
        )
    
    return text

def factor_status_to_user(factor_id: str, is_accept: bool) -> str:
    
    return f"📌 فاکتور ارسالی شما با شناسه __{factor_id}__ توسط ادمین {'✔ تایید' if is_accept else '❌ رد'} شد"

def plan_added(plan: V2rayPlansModel) -> str:
    return (
        "💥 Plan Added\n\n"
        
        f"**🆔 Plan ID :** __{plan.plan_id}__\n"
        f"**💯 Volume :** __{'نامحدود 😍' if plan.plan_volume == 0 else f'{plan.plan_volume:,} GB'}__\n"
        f"**🔹 Deadline :** __{plan.plan_deadline}__ Day\n"
        f"**🚫 Limit :** __{'بدون محدودیت 😍' if plan.plan_user_limit == 0 else f'{plan.plan_user_limit} Users'}__\n"
        f"**💲 Price :** __{plan.plan_price:,}__ IRT"
    )

def expired_deadline_notif_after(service_id: str, after_day: int) -> str:
    return f"**🔔 اطلاع رسانی: سرویس شما به شناسه : __{service_id}__ {after_day} روز است که منقضی شده است جهت تمدید اقدام کنید.**"

def expired_deadline_notif_before(service_id: str, before_day: int) -> str:
    return f"**🔔 اطلاع رسانی: سرویس شما به شناسه : __{service_id}__ {before_day} روز دیگر منقضی میشود, جهت تمدید اقدام کنید.**"

def expired_deadline_notif(service_id: str, *args) -> str:
    return f"**🔔 اطلاع رسانی: سرویس شما به شناسه : __{service_id}__ به دلیل عدم تمدید حذف شد.**"

def used_x_percent_volume(service_username: str, percent: int) -> str:
    if 0 <= percent <= 99:
        return f"**⚠️ شما __{percent}__ درصد حجم سرویس به شناسه __{service_username}__ را مصرف کرده اید, جهت تمدید اقدام کنید.**"
    return f"**حجم سرویس به شناسه __{service_username}__ به اتمام رسید, جهت تمدید اقدام کنید.**"

def show_plans(plan: V2rayPlansModel) -> str:
     return (
        "**📜 اطلاعات پلن انتخابی**\n\n"
        
        f"**🔋 حجم :** {'نامحدود' if plan.plan_volume == 0 else f'{plan.plan_volume} گیگابایت'}\n"
        f"**📅 مدت زمان :** {plan.plan_deadline}\n"
        f"**👥 محدودیت کاربر :** {'بدون محدودیت' if plan.plan_user_limit == 0 else f'{plan.plan_user_limit} کاربره'}\n"
        f"**💲 قیمت :** {plan.plan_price:,} تومان\n\n"
        
        "**⚠ در صورت تایید روی دکمه زیر کلیک کنید**\n\n"
        
        f"🤖 @{BOT_USERNAME}"
    )
     
def created_v2ray_service(service: V2rayServiceModel) -> str:
    return (
        "**🎈 تبریک سرویس شما ساخته شد**\n\n"
        
        f"**🆔 شناسه :** __{service.service_id}__\n"
        f"**👤 نام کاربری :** __{service.service_username}__\n"
        f"**🔋 حجم :** {'نامحدود' if service.service_volume == 0 else f'{service.service_volume} گیگابایت'}\n"
        f"**📅 انقضا :** {service.service_expire_time}\n"
        f"**👥 محدودیت کاربر :** {'بدون محدودیت' if service.service_user_limit == 0 else f'{service.service_user_limit} کاربره'}\n"
        f"**💲 قیمت :** {service.service_price:,} تومان\n\n"
        
        f"🤖 @{BOT_USERNAME}"
    )

# endregion

# region variable


ADMIN_PANEL = "💢 به پنل ادمین خوش آمدید"
CONTACT_US = "💬 تنها جهت پیگیری برداشتتان پیام دهید👇"
SELECT = "⭕️ یک مورد را انتخاب کنید👇"
BACKED = "🔙 بازگشتید"
NEW_UPDATE = "💭 در اپدیت های بعدی اضافه میشود"
CANCEL =  "📍 برای کنسل کردن از /cancel استفاده کنید"
CANCELED = "❤ عملیات با موفقیت کنسل شد"
DELETED = "❌ با موفقیت حذف شد"
ADDED = "✅ با موفقیت اضافه شد"
NO_YOU = "⛔ نمیتوانید روی خود کاری کنید"
IS_CREATOR = "⛔ ایشان سازنده ربات است"
USER_EXIST = "👤 این شخص در لیست وجود دارد"
USER_NOT_EXIST = "👤 این شخص در لیست وجود ندارد, دقت کنید"
ENTER_USER_ID = f"🔢 لطفا ایدی عددی را ارسال کنید\n\n{CANCEL}"
ENTER_TEXT = f"📜 لطفا متن را ارسال کنید : \n\n{CANCEL}"
ENTER_VALUE = f"📊 لطفا مقدار را وارد کنید : \n\n{CANCEL}"
ADD_CHANNEL = f"📌 لطفا ابتدا ربات را در کانال ادمین کرده و سپس یک پیام از کانال برای ربات فورارد کنید \n\n {CANCEL}"
ENTER_URL = f"🔑 لطفا لینک را ارسال کنید : \n\n{CANCEL}"
PLEASE_START_BOT = "⚠ باید اول ربات را استارت کند"
ENTER_NUMBER = "⛔ فقط مقدار عددی وارد کنید ⛔"
BOT_NOT_ADMIN = "🤖 ربات ادمین نیست"
ERROR = "⁉💔 مشکلی پیش امد لطفا مجدد تلاش کنید و اگر چندمین بار است این پیام را میبینید به برنامه نویس گزارش کنید"
UPDATED = "💥 اپدیت شد"
TEXT_IS_LONG = "❌ تعداد کاراکتر های ارسالی زیاد است لطفا کوتاه تر کنید"
ENTER_MESSAGE = "💎 لطفا پیام خود را ارسال کنید"
SENDING = "📌 درحال ارسال . . ."
CHANNEL_ALREADY_EXIST = "⚠ این کانال وجود دارد لطفا کانال دیگری را ارسال کنید"
JOIN_TO_CHANNELS = "⚠ برای فعالیت در ربات باید عضو کانال های زیر بشوید"
NOT_SEND = "🧶 پیام ارسال نشد, احتمالا ربات را بلاک کرده است"
SENDED = "✨ پیام با موفقیت ارسال شد"
NUMBER_FOR_DEPOSIT_CARD = "💳 مقداری که میخواهید شارژ کنید را فقط به صورت عددی و به تومان وارد کنید."
FACTOR_FOR_DEPOSIT_CARD = f"📸💳 لطفا مبلغ ذکر شده را به شماره کارت زیر ارسال کرده, سپس **اسکرین شات** واریزی را برای ما ارسال کنید\n\n{ConfigVariableChangable.CARD_INFO}\n"
FACTOR_NOT_FOUND = "❌ این فاکتور در لیست فاکتور های ذخیره شده وجود ندارد"
SEND_AMOUNT = "⚡ عالیه حالا مقداری که میخوای رو وارد کن"
ENTER_VOLUME = "⚠ مقدار حجم را وارد کنید\n⚠ توجه کنید حجم به گیگابایت است\n🔥 در صورت نامحدود بودن حجم **0** را وارد کنید"
ENTER_USER_LIMIT = "👥 لطفا محدودیت کاربر را وارد کنید\n🔥 در صورت نامحدود بودن تعداد کاربران **0** را وارد کنید"
ENTER_DEADLINE = "💢 تعداد روز برای انقضا را وارد کنید"
ENTER_LIMIT = "⌛ محدودیت استفاده را وارد کنید **به صورت تعداد روز**"
ENTER_PRICE = "💲 قیمت را وارد کنید : "
SELECT_PLAN = "📌 در این مرحله میتونید پلن مدنظرتونُ انتخاب کنید"
PLAN_NOT_FOUND = "**🔍 متاسفانه پلنی برای نمایش وجود ندارد**"
DEACTIVE = "**⛔ این بخش موقتا غیر فعال است**"
LOW_BALANCE = "**💸 متاسفانه موجودی شما کافی نمیباشد, لطفا ابتدا حساب خود را شارژ کنید سپس مجدد درخواست دهید.**"
# endregion


# region variable for change

class StringsVariableChangable:
    START_MENU = "🔹 سلام به ربات خوش اومدی, از منوی زیر انتخاب کن :"
    RULES = "متن پیش فرض قوانین"
    HELP = "متن پیش فرض راهنما"
    MESSAGE_TO_SUPPORT_TEXT = "متن پیشفرض توجیح کاربر برای پیام به پشتیبانی"

# endregion