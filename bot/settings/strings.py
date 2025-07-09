from typing import Iterable
from jdatetime import datetime as jdatetime
from models.channel_model import ChannelModel
from models.deposit_model import DepositModel
from models.user_model import UserModel
from models.v2ray_models import V2rayPlansModel, V2rayServiceModel
from settings.config import BOT_USERNAME, ConfigVariableChangable, INBOUNDS


# region ⇩ STRING GENERATION FUNCTIONS ⇩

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
    
    best_users_str = "\n".join(
        f"🏅 {i} ➤ __{user}__" 
        for i, user in enumerate(best_users, 1)
    )
    
    return (
        f"📊 **آمار سیستم**\n\n"
        f"👥 تعداد کاربران: **{users} نفر**\n"
        f"🔒 کانال‌های قفل شده: **{channels} کانال**\n\n"
        
        "🏆 **برترین کاربران**\n"
        f"{best_users_str}\n\n"
        
        "🛒 **آمار فروش V2ray**\n"
        f"▫ امروز: **{sell_v2ray_service_today} سرویس**\n"
        f"▫ دیروز: **{sell_v2ray_service_yesterday} سرویس**\n"
        f"▫ هفته گذشته: **{sell_v2ray_service_last_week} سرویس**\n"
        f"▫ ماه گذشته: **{sell_v2ray_service_last_month} سرویس**\n\n"
        
        "🧪 **آمار تست‌های فعال**\n"
        f"▫ امروز: **{v2ray_test_today} تست**\n"
        f"▫ دیروز: **{v2ray_test_yesterday} تست**\n"
        f"▫ هفته گذشته: **{v2ray_test_last_week} تست**\n"
        f"▫ ماه گذشته: **{v2ray_test_last_month} تست**"
    )

def my_account_info(user: UserModel) -> str:
    
    return (
        "**📄 حساب کاربری شما**\n\n"
        f"**• 🔎 آیــدی عــــددی :** `{user.user_id}`\n"
        f"**• 💳 مــــــوجــــودی :**__{user.balance:,}__ تومان\n"
        f"**• 📦 سـرویــس هـــا :** {len(user.v2ray_services)} سرویس فعال\n"
        f"**• 📅 تاریخ عضویت :** {jdatetime.fromgregorian(datetime=user.join_time).date().strftime('%Y/%m/%d')}"
    )

def referral_banner(user_id: int) -> str:
    return (
        "🚀 **سیستم زیرمجموعه‌گیری**\n\n"
        "🎁 با دعوت از دوستانتان **هدیه نقدی** دریافت کنید!\n\n"
        f"▫ مبلغ هدیه برای شما: **{ConfigVariableChangable.REFERRAL_BONUS:,} تومان**\n"
        f"▫ هدیه کاربر جدید: **{ConfigVariableChangable.ENTRY_PRIZE:,} تومان**\n\n"
        f"🔗 لینک دعوت شما:\n`https://t.me/{BOT_USERNAME}/?start={user_id}`"
    )

def referral_reply(user: UserModel) -> str:
    return (
        "📣 **راهنمای زیرمجموعه‌گیری**\n\n"
        f"✅ به ازای هر دعوت موفق: **{ConfigVariableChangable.REFERRAL_BONUS:,} تومان**\n\n"
        f"📈 تعداد زیرمجموعه‌های شما: **{len(user.user_referrals)} نفر**\n\n"
        "⚠️ لینک خود را فقط در کانال‌های معتبر به اشتراک بگذارید"
    )

def show_admins(admins: Iterable[UserModel]) -> str:
    admins_list = "\n".join(
        f"👮‍♂️ {idx+1} ➤ `{admin.user_id}`" 
        for idx, admin in enumerate(admins)
    )
    return f"🔐 **لیست ادمین‌ها**\n\n{admins_list}"

def message_sended(success_num: int) -> str:
    return f"✅ پیام با موفقیت به **{success_num} کاربر** ارسال شد"

def channel_deleted(channel: ChannelModel) -> str:
    return (
        "🗑 **حذف کانال**\n\n"
        f"▫ آیدی: `{channel.channel_id}`\n"
        f"▫ نام: {channel.channel_name}\n"
        f"▫ لینک: {channel.channel_url}\n\n"
        "⚠️ به دلیل حذف ربات از ادمین‌ها، این کانال از سیستم حذف شد"
    )

def referral_bonus(invited_user_id: int, amount: int) -> str:
    return (
        f"🎉 **هدیه زیرمجموعه جدید!**\n\n"
        f"▫ کاربر دعوت شده: `{invited_user_id}`\n"
        f"▫ مبلغ پاداش: **{amount:,} تومان**\n\n"
        "💰 این مبلغ به موجودی شما افزوده شد"
    )

def user_info(user: UserModel) -> str:
    services = "\n".join([f"`{service.service_sub_url}`" for service in user.v2ray_services])
    return (
        "👤 **اطلاعات کاربر**\n\n"
        f"🔢 شناسه: `{user.user_id}`\n"
        f"💵 موجودی: **{user.balance:,} تومان**\n"
        f"🏭 تعداد فاکتور های ارسالی: **{len(user.factors)}**\n"
        f"📈 زیرمجموعه‌ها: **{len(user.user_referrals)} نفر**\n\n"
        f"💎 سرویس ها : \n\n"
        f"{services}"
    )

def increase_user_balance(value: float | int) -> str:
    return f"💰 **افزایش موجودی**\n\nمبلغ **{value:,} تومان** به حساب شما افزوده شد"

def reduce_user_balance(value: float | int) -> str:
    return f"📉 **کاهش موجودی**\n\nمبلغ **{value:,} تومان** از حساب شما کسر شد"

def factor_geted(factor_id: str) -> str:
    return (
        "📬 **فاکتور ثبت شد**\n\n"
        f"🔢 شناسه پیگیری: `{factor_id}`\n\n"
        "⏳ لطفاً تا بررسی توسط ادمین شکیبا باشید (حداکثر ۲۴ ساعت)\n"
        "⚠️ در صورت تأخیر با پشتیبانی تماس بگیرید"
    )
    
def send_factor_to_admin(factor: DepositModel) -> str:
    status_icon = "✅" if factor.status is True else "❌" if factor.status is False else "❓"
    status_text = (
        "تایید شده" if factor.status is True 
        else "رد شده" if factor.status is False 
        else "در انتظار بررسی"
    )
    
    return (
        "🧾 **فاکتور پرداخت**\n\n"
        f"👤 کاربر: [{factor.account_name}](tg://user?id={factor.user_id})\n"
        f"📛 نام کاربری: @{factor.username}\n"
        f"💳 مبلغ: **{factor.amount:,} تومان**\n"
        f"📅 زمان: {factor.datetime}\n\n"
        f"🔄 وضعیت: {status_icon} **{status_text}**\n"
        f"👨‍💻 توسط ادمین: `{factor.acc_or_reject_by_user_id}`"
    )

def factor_status_to_user(factor_id: str, is_accept: bool) -> str:
    status = "✅ تایید شد" if is_accept else "❌ رد شد"
    return f"📌 وضعیت فاکتور `{factor_id}`:\n\n**{status}**"

def plan_added(plan: V2rayPlansModel) -> str:
    return (
        "🆕 **پلن جدید افزوده شد**\n\n"
        f"🔢 شناسه: `{plan.plan_id}`\n"
        f"🖋 نام: {plan.plan_name}\n"
        f"📦 حجم: **{'∞ نامحدود' if plan.plan_volume == 0 else f'{plan.plan_volume:,} گیگابایت'}**\n"
        f"⏳ مدت: **{plan.plan_deadline} روز**\n"
        f"👥 محدودیت کاربر: **{'♾ بدون محدودیت' if plan.plan_user_limit == 0 else f'{plan.plan_user_limit} کاربر'}**\n"
        f"💲 قیمت: **{plan.plan_price:,} تومان**"
    )

def expired_deadline_notif_after(service_id: str, after_day: int) -> str:
    return f"⚠️ **توجه!**\nسرویس `{service_id}` **{after_day} روز پیش** منقضی شده است\n🔻 جهت تمدید فوری اقدام کنید"

def expired_deadline_notif_before(service_id: str, before_day: int) -> str:
    return f"⏳ **هشدار انقضا!**\nسرویس `{service_id}` تا **{before_day} روز** دیگر منقضی میشود\n🔄 لطفاً نسبت به تمدید اقدام نمایید"

def expired_deadline_notif(service_id: str) -> str:
    return f"🚫 **حذف سرویس!**\nسرویس `{service_id}` به دلیل عدم تمدید از سیستم حذف شد"

def used_x_percent_volume(service_username: str, percent: int) -> str:
    if percent < 100:
        return f"⚠️ **هشدار مصرف حجم!**\nسرویس `{service_username}`\n▫ مصرف شده: **{percent}%**\n🔄 جهت تمدید اقدام کنید"
    return f"🚫 **اتمام حجم!**\nسرویس `{service_username}`\n▫ حجم کاملاً مصرف شد!\n🔻 فوراً تمدید کنید"

def show_plans(plan: V2rayPlansModel) -> str:
     return (
        "📝 **جزئیات پلن**\n\n"
        f"📦 حجم: **{'♾ نامحدود' if plan.plan_volume == 0 else f'{plan.plan_volume} گیگابایت'}**\n"
        f"⏳ مدت: **{plan.plan_deadline} روز**\n"
        f"👥 محدودیت: **{'👤 بدون محدودیت' if plan.plan_user_limit == 0 else f'{plan.plan_user_limit} کاربر'}**\n"
        f"💲 قیمت: **{plan.plan_price:,} تومان**\n\n"
        "🔻 برای تأیید نهایی انتخاب خود، دکمه زیر را فشار دهید"
    )
     
def show_v2ray_service(service: V2rayServiceModel, service_status: str) -> str:

    return (
        "<b>🌐 اشتراک VIP شما</b>\n\n"
        
        "<b>💡 اطلاعات سرویس</b>\n"
        f"<b>• 📋 نـام اشـتـراک</b> : <code>{service.service_name}</code>\n"
        f"<b>• 🔋 حـجـم سـرویــس</b> : {'نامحدود ♾️' if service.service_volume == 0 else f'<code>{service.service_volume}</code> گیگابایت'}\n"
        f"<b>• 👥 تعداد کاربر مجاز</b> : {'نامحدود ♾️' if service.service_user_limit == 0 else f'<code>{service.service_user_limit}</code> کاربر 🔖'}\n"
        f"<b>• 🔘 وضعیت سرویس</b> : {'فــعــال ✅' if service_status in ('active', None) else 'غیرفــعــال ❌'}\n"
        f"<b>• 🗓 اع‍ـت‍ـبـار سـرویس</b> : <code>{(service.service_expire_time - service.service_created_time).days}</code> روز  ⏳\n"
        f"<b>• 🛡 اطلاعات سرویس:  <a href='{service.service_sub_url}'><i>View</i></a> •</b>\n\n"
        f"<b>🔗 لینک اشتراک VIP ↓</b>\n<blockquote><code>{service.service_sub_url}</code></blockquote>"
        "\n\n<b>⚙ از منوی زیر سرویس خود را مدیریت کنید :</b>"
    )

def service_v2ray_name_edited(new_name: str) -> str:
    return f"✅ نام سرویس به {new_name} تغییر یافت ."

# endregion 

# region ⇩ STATIC STRING VARIABLES ⇩

ADMIN_PANEL = "🛠️ **پنل مدیریتی | دسترسی‌های ادمین**"
CONTACT_US = "📩 **پشتیبانی فنی**\n\n▫️ جهت پیگیری تراکنش‌ها و مشکلات فنی پیام دهید"
SELECT = "🔻 لطفاً گزینه مورد نظر را انتخاب نمایید"
BACKED = "↩️ بازگشت به منوی قبلی"
NEW_UPDATE = "🛠️ این قابلیت در آپدیت‌های آتی اضافه خواهد شد"
CANCELED = "❌ عملیات با موفقیت لغو شد"
DELETED = "🗑️ مورد با موفقیت حذف شد"
ADDED = "✅ مورد با موفقیت افزوده شد"
NO_YOU = "⛔ امکان انجام این عمل روی حساب خود وجود ندارد"
IS_CREATOR = "👑 این کاربر سازنده ربات است"
USER_EXIST = "⚠️ کاربر مورد نظر در لیست موجود است"
USER_NOT_EXIST = "🔍 کاربر مورد نظر یافت نشد"
ENTER_USER_ID = f"🔢 لطفاً شناسه عددی کاربر را وارد نمایید"
ENTER_TEXT = f"📝 لطفاً متن مورد نظر را ارسال کنید"
ENTER_VALUE = f"🔢 لطفاً مقدار عددی را وارد نمایید"
ADD_CHANNEL = f"➕ برای افزودن کانال:\n1. ربات را ادمین کنید\n2. یک پیام از کانال فوروارد نمایید"
ENTER_URL = f"🔗 لطفاً لینک معتبر را ارسال نمایید"
PLEASE_START_BOT = "⚠️ کاربر باید ابتدا ربات را استارت کند"
ENTER_NUMBER = "🔢 لطفاً فقط عدد وارد نمایید"
BOT_NOT_ADMIN = "🤖 ربات در کانال مورد نظر ادمین نیست"
ERROR = "⚠️ خطای سیستمی! لطفاً مجدداً تلاش نمایید"
UPDATED = "🔄 اطلاعات با موفقیت بروزرسانی شد"
TEXT_IS_LONG = "📜 حجم متن بیش از حد مجاز! لطفاً متن کوتاه‌تر ارسال نمایید"
ENTER_MESSAGE = "✉️ لطفاً پیام خود را وارد نمایید"
SENDING = "⏳ در حال ارسال پیام..."
CHANNEL_ALREADY_EXIST = "⚠️ این کانال قبلاً در سیستم ثبت شده است"
JOIN_TO_CHANNELS = "📢 برای ادامه فعالیت، لطفاً عضو کانال‌های زیر شوید:"
NOT_SEND = "❌ ارسال ناموفق! (کاربر ربات را بلاک کرده است)"
SENDED = "✅ پیام با موفقیت ارسال شد"
NUMBER_FOR_DEPOSIT_CARD = "💳 مبلغ مورد نظر برای شارژ را به تومان وارد نمایید:"
FACTOR_FOR_DEPOSIT_CARD = (
    f"🧾 **روش واریز:**\n\n"
    f"1. واریز **مبلغ دقیق** به کارت:\n`{ConfigVariableChangable.CARD_INFO}`\n"
    f"2. ارسال تصویر فیش واریزی\n\n"
    f"⚠️ بدون ارسال فیش، تراکنش تأیید نخواهد شد"
)
FACTOR_NOT_FOUND = "🔍 فاکتور مورد نظر یافت نشد"
SEND_AMOUNT = "💵 لطفاً مبلغ مورد نظر را وارد نمایید:"
ENTER_VOLUME = "📦 حجم سرویس را به گیگابایت وارد کنید (0 = نامحدود):"
ENTER_USER_LIMIT = "👥 محدودیت کاربر را وارد نمایید (0 = نامحدود):"
ENTER_DEADLINE = "⏳ مدت اعتبار سرویس را به روز وارد نمایید:"
ENTER_LIMIT = "⌛ محدودیت زمانی استفاده را وارد نمایید (روز):"
ENTER_PRICE = "💲 قیمت سرویس را به تومان وارد نمایید:"
SELECT_PLAN = "📋 لطفاً پلن مورد نظر خود را انتخاب نمایید:"
PLAN_NOT_FOUND = "🔍 پلن فعالی یافت نشد"
DEACTIVE = "⛔ این سرویس موقتاً غیرفعال می‌باشد"
LOW_BALANCE = "⚠️ موجودی حساب شما کافی نیست!\n▫ لطفاً ابتدا اقدام به شارژ حساب نمایید"
TEST_DEADLINE_NOT_END = "⏳ سرویس تست قبلی شما هنوز فعال است!\n▫ پس از اتمام دوره مجدداً اقدام نمایید"
ENTER_INBOUND = f"🌐 لطفاً اینباند را انتخاب نمایید:\n\n" + "\n".join([f"• `{inbound}`" for inbound in INBOUNDS])
WAIT = "⏳ لطفاً چند لحظه صبر نمایید..."
SELECT_SERVICE = "**🗂 لطفا سرویس مورد نظر خود را انتخاب کنید :**"
SERVICE_NOT_FOUND = "🔍 سرویسی برای نمایش ندارید, میتوانید سرویس تهیه کنید."
V2RAY_SERVICE_HELP = "متن پیش فرض راهنما"
SERVICE_DELETED = "**🗑 سرویس شما به موفقیت حذف شد**"
ENTER_NAME = "**🖊 لطفا نام پلن را وارد کنید**"
ENTER_SERVICE_NAME = (
    "🆕 لطفا نام جدید سرویس خود را وارد کنید :\n"
    "<blockquote>❗️ فقط از حروف انگلیسی و اعداد مجاز است و برای فاصله از علامت آندرلاین (_) استفاده کنید .</blockquote>"
)


# endregion 

# region ⇩ CONFIGURABLE STRINGS ⇩


class StringsVariableChangable:
    START_MENU = (
        "🌟 به سامانه مدیریت سرویس‌های V2Ray خوش آمدید!\n\n"
        "▫️ جهت مشاهده امکانات از منوی زیر انتخاب نمایید:"
    )
    RULES = (
        "📜 **قوانین استفاده**\n\n"
        "1. هرگونه سوءاستفاده از سرویس ممنوع\n"
        "2. مسئولیت استفاده بر عهده کاربر\n"
        "3. محدودیت‌های فنی طبق پلن انتخابی اعمال می‌شود"
    )
    HELP = (
        "🆘 **راهنمای سیستم**\n\n"
        "• /start - راه‌اندازی ربات\n"
        "⚠️ جهت مشاهده راهنمای کامل به کانال ما مراجعه نمایید"
    )
    MESSAGE_TO_SUPPORT_TEXT = (
        "📩 **ارتباط با پشتیبانی**\n\n"
        "▫️ پیام خود را در قالب زیر ارسال نمایید:\n"
        "• موضوع: [عنوان درخواست]\n"
        "• شرح مشکل: [توضیح کامل]\n\n"
        "🕒 زمان پاسخگویی: حداکثر 24 ساعت"
    )

# endregion 
