from typing import Iterable, Optional
from jdatetime import datetime as jdatetime
from datetime import datetime
from models.channel_model import ChannelModel
from models.deposit_model import DepositModel
from models.user_model import UserModel
from models.v2ray_models import V2rayPlansModel, V2rayServiceModel
from settings.config import BOT_USERNAME, QUESTION_URL, INBOUNDS, ConfigVariableChangable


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
    
    best_users_str = "\n".join(f"<b>🏅 {i}</b> ➤ <i>{user}</i>" for i, user in enumerate(best_users, 1))
    
    return (
        f"<b>📊 آمار سیستم</b>\n\n"
        f"<b>👥 تعداد کاربران:</b> <code>{users} نفر</code>\n"
        f"<b>🔒 کانال‌های قفل شده:</b> <code>{channels} کانال</code>\n\n"
        
        "<b>🏆 برترین کاربران</b>\n"
        f"{best_users_str}\n\n"
        
        "<b>🛒 آمار فروش V2ray</b>\n"
        f"<b>▫ امروز:</b> <code>{sell_v2ray_service_today} سرویس</code>\n"
        f"<b>▫ دیروز:</b> <code>{sell_v2ray_service_yesterday} سرویس</code>\n"
        f"<b>▫ هفته گذشته:</b> <code>{sell_v2ray_service_last_week} سرویس</code>\n"
        f"<b>▫ ماه گذشته:</b> <code>{sell_v2ray_service_last_month} سرویس</code>\n\n"
        
        "<b>🧪 آمار تست‌های فعال</b>\n"
        f"<b>▫ امروز:</b> <code>{v2ray_test_today} تست</code>\n"
        f"<b>▫ دیروز:</b> <code>{v2ray_test_yesterday} تست</code>\n"
        f"<b>▫ هفته گذشته:</b> <code>{v2ray_test_last_week} تست</code>\n"
        f"<b>▫ ماه گذشته:</b> <code>{v2ray_test_last_month} تست</code>"
    )

def my_account_info(user: UserModel) -> str:
    
    return (
        "<b>📄 حساب کاربری شما</b>\n\n"
        f"<b>• 🔎 آیــدی عــــددی :</b> <code>{user.user_id}</code>\n"
        f"<b>• 💳 مــــــوجــــودی :</b> <code>{int(user.balance):,}</code> تومان\n"
        f"<b>• 📦 سـرویــس هـــا :</b> {len(user.v2ray_services)} سرویس فعال\n"
        f"<b>• 📅 تاریخ عضویت :</b> {jdatetime.fromgregorian(datetime=user.join_time).date().strftime('%Y/%m/%d')}"
    )

def show_admins(admins: Iterable[UserModel]) -> str:
    admins_list = "\n".join(
        f"<b>👮‍♂️ {idx+1}</b> ➤ <code>{admin.user_id}</code>" 
        for idx, admin in enumerate(admins)
    )
    return f"<b>🔐 لیست ادمین‌ها</b>\n\n{admins_list}"

def message_sended(success_num: int) -> str:
    return f"<b>✅ پیام با موفقیت به</b> <code>{success_num} کاربر</code> <b>ارسال شد</b>"

def channel_deleted(channel: ChannelModel) -> str:
    return (
        "<b>🗑 حذف کانال</b>\n\n"
        f"<b>▫ آیدی:</b> <code>{channel.channel_id}</code>\n"
        f"<b>▫ نام:</b> {channel.channel_name}\n"
        f"<b>▫ لینک:</b> {channel.channel_url}\n\n"
        "<b>⚠️ به دلیل حذف ربات از ادمین‌ها، این کانال از سیستم حذف شد</b>"
    )

def referral_banner(user: UserModel) -> str:

    return (
        "<b>💵 افزایش موجودی با دعوت دوستان</b>\n\n"

        "<b>🔖 راهنما :</b>\n\n"

        f"• 1. لینک دعوت را به دوستان خود بفرستید ، در صورتی که دوستانتان با لینک دعوت شما ربات را استارت بزنند موجودی {ConfigVariableChangable.ENTRY_PRIZE:,} تومان به آنها تعلق خواهد گرفت.\n\n"

        f"• 2. در صورت خرید موفق از سوی دوستانتان {ConfigVariableChangable.REFERRAL_BONUS:,} تومان به موجودی شما اضافه خواهد شد.\n\n"

        f"<blockquote>📝 خلاصه : هر دعوت ← {ConfigVariableChangable.ENTRY_PRIZE:,} تومان هدیه به دوست شما ← {ConfigVariableChangable.REFERRAL_BONUS:,} تومان به حساب شما در صورت خرید موفق توسط دوست شما</blockquote>\n"
        "<b>🔗 لینک دعوت شما</b>\n"
        f"<code>https://t.me/BaseTelegramBot/?start={user.user_id}</code>\n\n"

        f"<b>🤵🏻 تعداد دعوت های شما</b> : <code>{len(user.user_referrals)}</code>\n"
        f"<b>💵 موجودی بدست آمده</b> : <code>{user.referral_income:,}</code> تومان"
    )

def referral_geted(invited_user_id: int) -> str:
    
    return (
        f"<b>🤵🏻 کاربر <code>{invited_user_id}</code> با لینک دعوت شما به ربات پیوست.</b>\n\n"
        
        "<blockquote>💵 با اولین خرید ایشان مبلغ هدیه به موجودی شما اضافه خواهد شد.</blockquote>"
    )

def referral_bonus(amount: int, balance: int | float) -> str:
    
    return (
        f"<b>➕ هدیه زیر مجموعه به موجودی شما اضافه شد.</b>\n\n"
        
        f"🗳 مــبـلــغ هــدیــه : {int(amount):,}\n\n"
        
        f"💵 موجودی جدید : {int(balance):,}"
    )

def user_info(user: UserModel) -> str:
    services = "\n".join([f"<code>{service.service_sub_url}</code>" for service in user.v2ray_services])
    return (
        "<b>👤 اطلاعات کاربر</b>\n\n"
        f"<b>🔢 شناسه:</b> <code>{user.user_id}</code>\n"
        f"<b>💵 موجودی:</b> <code>{user.balance:,} تومان</code>\n"
        f"<b>🏭 تعداد فاکتور های ارسالی:</b> <code>{len(user.factors)}</code>\n"
        f"<b>📈 زیرمجموعه‌ها:</b> <code>{len(user.user_referrals)} نفر</code>\n\n"
        f"<b>💎 سرویس ها :</b> \n\n"
        f"{services}"
    )

def increase_user_balance(value: float | int) -> str:
    return f"<b>💰 افزایش موجودی</b>\n\n<b>مبلغ</b> <code>{value:,} تومان</code> <b>به حساب شما افزوده شد</b>"

def reduce_user_balance(value: float | int) -> str:
    return f"<b>📉 کاهش موجودی</b>\n\n<b>مبلغ</b> <code>{value:,} تومان</code> <b>از حساب شما کسر شد</b>"

def factor_geted(factor_id: str) -> str:
    return (
        "<b>⏳ رسید ثبت شد. لطفاً چند لحظه برای تأیید نهایی منتظر بمانید.</b>\n"
        "<blockquote>⏱️فرایند تایید رسید ممکنه بین 1 تا 5 دقیقه طول بکشه ، لطفا صبور باشید .</blockquote>\n"
        f"🧾 شناسه پیگیری : <code>{factor_id}</code>"
    )
    
def send_factor_to_admin(factor: DepositModel) -> str:
    status_icon = "✅" if factor.status is True else "❌" if factor.status is False else "❓"
    status_text = (
        "تایید شده" if factor.status is True 
        else "رد شده" if factor.status is False 
        else "در انتظار بررسی"
    )
    
    return (
        "<b>🧾 فاکتور پرداخت</b>\n\n"
        f"<b>👤 کاربر:</b> <a href='tg://user?id={factor.user_id}'>{factor.account_name}</a>\n"
        f"<b>📛 نام کاربری:</b> @{factor.username}\n"
        f"<b>💳 مبلغ:</b> <code>{factor.amount:,} تومان</code>\n"
        f"<b>📅 زمان:</b> {factor.datetime}\n\n"
        f"<b>🔄 وضعیت:</b> {status_icon} <b>{status_text}</b>\n"
        f"<b>👨‍💻 توسط ادمین:</b> <code>{factor.acc_or_reject_by_user_id}</code>"
    )

def factor_status_to_user(factor: DepositModel, is_accept: bool) -> str:
    status = "✅ رسید شما تأیید شد." if is_accept else "❌ رسید شما رد شد."
    return (
        f"<b>{status}</b>\n"
        f"<blockquote>🧾شناسه رسید : {factor.factor_id}</blockquote>\n\n"
        
        f"• 💵 حساب شما به مبلغ {int(factor.amount):,} تومان شارژ شد .\n\n"
        
        f"• 💳 موجودی حساب شما : {int(factor.user.balance):,}"
    )

def plan_added(plan: V2rayPlansModel) -> str:
    return (
        "<b>🆕 پلن جدید افزوده شد</b>\n\n"
        f"<b>🔢 شناسه:</b> <code>{plan.plan_id}</code>\n"
        f"<b>🖋 نام:</b> {plan.plan_name}\n"
        f"<b>📦 حجم:</b> <code>{'∞ نامحدود' if plan.plan_volume == 0 else f'{plan.plan_volume:,} گیگابایت'}</code>\n"
        f"<b>⏳ مدت:</b> <code>{plan.plan_deadline} روز</code>\n"
        f"<b>👥 محدودیت کاربر:</b> <code>{'♾ بدون محدودیت' if plan.plan_user_limit == 0 else f'{plan.plan_user_limit} کاربر'}</code>\n"
        f"<b>💲 قیمت:</b> <code>{plan.plan_price:,} تومان</code>"
    )

def expired_deadline_notif_after(service_id: str, after_day: int) -> str:
    
    if after_day < 0: 
        after_day *= -1
    
    return (
        f"⚠️ <b>یادآوری مهم: سرویس شما منقضی شده است</b>\n"
        f"سرویس <code>{service_id}</code>، <b>{after_day} روز پیش</b> منقضی شده است.\n"
        "<blockquote>📌 <b>لطفاً برای جلوگیری از حذف، در اولین فرصت نسبت به تمدید سرویس اقدام فرمایید.</b></blockquote>"
    )

def expired_deadline_notif_before(service_id: str, before_day: int) -> str:
    return (
        f"⏳ <b>هشدار: سرویس شما به‌زودی منقضی می‌شود</b>\n"
        f"سرویس <code>{service_id}</code> تنها <b>{before_day} روز دیگر</b> اعتبار دارد.\n"
        "<blockquote>🔁 <b>برای جلوگیری از قطعی، لطفاً همین حالا سرویس خود را تمدید نمایید.</b></blockquote>"
    )

def expired_deadline_notif(service_id: str, *args) -> str:
    return (
        f"🗑️ <b>سرویس حذف شد</b>\n"
        f"سرویس <code>{service_id}</code> به‌دلیل عدم تمدید، <b>از سیستم حذف شده است.</b>\n"
        "<blockquote>💡 <b>در صورت نیاز می‌توانید سرویس جدیدی ثبت نمایید.</b></blockquote>"
    )

def used_x_percent_volume(service_username: str, percent: int) -> str:
    if percent < 100:
        return (
            f"📊 <b>هشدار مصرف حجم</b>\n"
            f"سرویس <code>{service_username}</code>\n"
            f"📈 <b>میزان مصرف:</b> <code>{percent}%</code>\n"
            "<blockquote>🔄 <b>لطفاً جهت جلوگیری از توقف، سرویس را تمدید فرمایید.</b></blockquote>"
        )
    return (
        f"🚫 <b>حجم سرویس به پایان رسید</b>\n"
        f"سرویس <code>{service_username}</code>\n"
        "📉 <b>تمامی حجم مصرف شده است.</b>\n"
        "<blockquote>✅ <b>برای ادامه استفاده، لطفاً فوراً سرویس را تمدید کنید.</b></blockquote>"
    )

def show_plans(plan: V2rayPlansModel) -> str:
     return (
        "<b>📄 جزئیات سرویس</b>\n\n"
        f"<b>🔋 حجم </b>: {'♾ نامحدود' if plan.plan_volume == 0 else f' <code>{plan.plan_volume}</code> گیگابایت'}\n"
        f"<b>⏰ مدت </b>: <code>{plan.plan_deadline} روز</code>\n"
        f"<b>👥 تعداد </b>: <code>{'👤 بدون محدودیت' if plan.plan_user_limit == 0 else f'{plan.plan_user_limit} کاربر'}</code>\n"
        f"<b>💵 قیمت </b>: <code>{int(plan.plan_price):,} تومان</code>\n\n"
        
        "<blockquote>✅ برای تایید و ساخت سرویس گزینه تایید را انتخاب کنید.</blockquote>"
    )
     
def show_v2ray_service(service: V2rayServiceModel, service_status: str) -> str:

    return (
        "<b>🌐 اشتراک VIP شما</b>\n\n"
        
        "<b>💡 اطلاعات سرویس</b>\n"
        f"<b>• 📋 نـام اشـتـراک</b> : <code>{service.service_name}</code>\n"
        f"<b>• 🔋 حـجـم سـرویــس</b> : {'نامحدود ♾️' if service.service_volume == 0 else f'<code>{service.service_volume}</code> گیگابایت'}\n"
        f"<b>• 👥 تعداد کاربر مجاز</b> : {'نامحدود ♾️' if service.service_user_limit == 0 else f'<code>{service.service_user_limit}</code> کاربر 🔖'}\n"
        f"<b>• 🔘 وضعیت سرویس</b> : {'فــعــال ✅' if service_status in ('active', None) else 'غیرفــعــال ❌'}\n"
        f"<b>• 🗓 اع‍ـت‍ـبـار سـرویس</b> : <code>{(service.service_expire_time - datetime.now()).days}</code> روز  ⏳\n"
        f"<b>• 🛡 اطلاعات سرویس:  <a href='{service.service_sub_url}'><i>View</i></a> •</b>\n\n"
        f"<b>🔗 لینک اشتراک VIP ↓</b>\n<blockquote><code>{service.service_sub_url}</code></blockquote>"
        "\n\n<b>⚙ از منوی زیر سرویس خود را مدیریت کنید :</b>"
    )

def service_v2ray_name_edited(new_name: str) -> str:
    return f"<b>✅ نام سرویس به</b> <code>{new_name}</code> <b>تغییر یافت .</b>"

def send_factor_for_deposit_card(amount: int | float) -> str:
    return (
        f"<b>💳 کارت به کارت</b>\n\n"
        
        f"<b>1. 💵 لطفا مبلغ {int(amount):,} تومان به به شماره کارت زیر واریز کنید :\n</b>"
        f"{ConfigVariableChangable.CARD_INFO}\n\n"
        
        "<b>2. 🧾 رسید واریزی را زیر همین پیغام ارسال کنید :</b>"
    )

def show_factors(factors: list[DepositModel], start_number: Optional[int] = 0) -> str:
    
    text = "🗃 تاریخچه پرداخت ها\n\n"
    factors_text = [f"{i}.🔖 {(factor.amount):,} تومان  -  {jdatetime.fromgregorian(datetime=factor.datetime).strftime('%H:%M  |  %Y/%m/%d')}" for i, factor in enumerate(factors, start_number)]
    factors_text = "\n".join(factors_text)

    return text + factors_text
    
# endregion 

# region ⇩ STATIC STRING VARIABLES ⇩

ADMIN_PANEL = "<b>🛠️ پنل مدیریتی | دسترسی‌های ادمین</b>"
CONTACT_US = "<b>📩 پشتیبانی فنی</b>\n\n<b>▫️ جهت پیگیری تراکنش‌ها و مشکلات فنی پیام دهید</b>"
SELECT = "<b>🏷 لطفاً گزینه مورد نظر را انتخاب نمایید</b>"
BACKED = "<b>↩️ بازگشت به منوی قبلی</b>"
NEW_UPDATE = "<b>🛠️ این قابلیت در آپدیت‌های آتی اضافه خواهد شد</b>"
CANCELED = "<b>❌ عملیات با موفقیت لغو شد</b>"
DELETED = "<b>🗑️ مورد با موفقیت حذف شد</b>"
ADDED = "<b>✅ مورد با موفقیت افزوده شد</b>"
NO_YOU = "<b>⛔ امکان انجام این عمل روی حساب خود وجود ندارد</b>"
IS_CREATOR = "<b>👑 این کاربر سازنده ربات است</b>"
USER_EXIST = "<b>⚠️ کاربر مورد نظر در لیست موجود است</b>"
USER_NOT_EXIST = "<b>🔍 کاربر مورد نظر یافت نشد</b>"
ENTER_USER_ID = f"<b>🔢 لطفاً شناسه عددی کاربر را وارد نمایید</b>"
ENTER_TEXT = f"<b>📝 لطفاً متن مورد نظر را ارسال کنید</b>"
ENTER_VALUE = f"<b>🔢 لطفاً مقدار عددی را وارد نمایید</b>"
ADD_CHANNEL = f"<b>➕ برای افزودن کانال:</b>\n<b>1. ربات را ادمین کنید</b>\n<b>2. یک پیام از کانال فوروارد نمایید</b>"
ENTER_URL = f"<b>🔗 لطفاً لینک معتبر را ارسال نمایید</b>"
PLEASE_START_BOT = "<b>⚠️ کاربر باید ابتدا ربات را استارت کند</b>"
ENTER_NUMBER = "<b>🔢 لطفاً فقط عدد وارد نمایید</b>"
BOT_NOT_ADMIN = "<b>🤖 ربات در کانال مورد نظر ادمین نیست</b>"
ERROR = "<b>⚠️ خطای سیستمی! لطفاً مجدداً تلاش نمایید</b>"
UPDATED = "<b>🔄 اطلاعات با موفقیت بروزرسانی شد</b>"
TEXT_IS_LONG = "<b>📜 حجم متن بیش از حد مجاز! لطفاً متن کوتاه‌تر ارسال نمایید</b>"
ENTER_MESSAGE = "<b>✉️ لطفاً پیام خود را وارد نمایید</b>"
SENDING = "<b>⏳ در حال ارسال پیام...</b>"
CHANNEL_ALREADY_EXIST = "<b>⚠️ این کانال قبلاً در سیستم ثبت شده است</b>"
JOIN_TO_CHANNELS = "<b>📢 برای ادامه فعالیت، لطفاً عضو کانال‌های زیر شوید:</b>"
NOT_SEND = "<b>❌ ارسال ناموفق! (کاربر ربات را بلاک کرده است)</b>"
SENDED = "<b>✅ پیام با موفقیت ارسال شد</b>"
NUMBER_FOR_DEPOSIT_CARD = "<b>💳 مبلغ مورد نظر برای شارژ را به تومان وارد نمایید:</b>"
FACTOR_NOT_FOUND = "<b>🔍 فاکتور مورد نظر یافت نشد</b>"
SEND_AMOUNT = "<b>💵 لطفاً مبلغ مورد نظر را وارد نمایید:</b>"
ENTER_VOLUME = "<b>📦 حجم سرویس را به گیگابایت وارد کنید (0 = نامحدود):</b>"
ENTER_USER_LIMIT = "<b>👥 محدودیت کاربر را وارد نمایید (0 = نامحدود):</b>"
ENTER_DEADLINE = "<b>⏳ مدت اعتبار سرویس را به روز وارد نمایید:</b>"
ENTER_LIMIT = "<b>⌛ محدودیت زمانی استفاده را وارد نمایید (روز):</b>"
ENTER_PRICE = "<b>💲 قیمت سرویس را به تومان وارد نمایید:</b>"
SELECT_PLAN = "<b>📋 لطفاً پلن مورد نظر خود را انتخاب نمایید:</b>"
PLAN_NOT_FOUND = "<b>🔍 پلن فعالی یافت نشد</b>"
DEACTIVE = "<b>⛔ این سرویس موقتاً غیرفعال می‌باشد</b>"
LOW_BALANCE = (
    "<b>❗️ موجودی حساب شما کافی نیست !</b>\n"
    "<blockquote>➕ در صورت نیاز از منوی زیر موجودی خود را افزایش دهید .</blockquote>"
)
TEST_DEADLINE_NOT_END = "<b>⏳ سرویس تست قبلی شما هنوز فعال است!</b>\n<b>▫ پس از اتمام دوره مجدداً اقدام نمایید</b>"
ENTER_INBOUND = f"<b>🌐 لطفاً اینباند را انتخاب نمایید:</b>\n\n" + "\n".join([f"<b>•</b> <code>{inbound}</code>" for inbound in INBOUNDS])
WAIT = "⏳"
SELECT_SERVICE = "<b>🗂 لطفا سرویس مورد نظر خود را انتخاب کنید :</b>"
SERVICE_NOT_FOUND = "<b>🔍 سرویسی برای نمایش ندارید, میتوانید سرویس تهیه کنید.</b>"
V2RAY_SERVICE_HELP = "<b>متن پیش فرض راهنما</b>"
SERVICE_DELETED = "<b>🗑 سرویس شما به موفقیت حذف شد</b>"
ENTER_NAME = "<b>🖊 لطفا نام پلن را وارد کنید</b>"
ENTER_SERVICE_NAME = (
    "<b>🆕 لطفا نام جدید سرویس خود را وارد کنید :</b>\n"
    "<blockquote><b>❗️ فقط از حروف انگلیسی و اعداد مجاز است و برای فاصله از علامت آندرلاین (_) استفاده کنید .</b></blockquote>"
)
ENTER_CARD_INFO = (
    "**لطفا اطلاعات کارت رو وارد کنید, میتوانید از فرمت زیر استفاده کنید**\n\n"
    "```<blockquote><code>6037999999999</code></blockquote>\n"
    "l🤵🏻 مدرن یار (با ضربه کپی کنید)```"
)
SERVICE_CREATED = (
    "<b>✅ سرویس شما باموفقیت ساخته شد.</b>\n"

    "<blockquote>⭕️ برای دریافت لینک اتصال و اطلاعات و تنظیمات سرویس و ... از کلید های ربات به بخش « 📦سرویس های من » مراجعه کنید.</blockquote>\n\n"
    
    "📲 یا میتوانید از طریق دکمه زیر مستقیما به  اشتراک خود دسترسی پیدا کنید ."
)
CHANGE_V2RAY_SUB_URL_WAIT = "<b>🔄 در حال تغییر لینک ...</b>"
V2RAY_SUB_URL_CHANGED = "✅ لینک اشتراک شما با موفقیت تغییر کرد و لینک قبلی منقضی شد. برای استفاده لطفا لینک جدید را کپی کرده و وارد برنامه کنید."
FACTOR_NOT_FOUND = "🔍 فاکتوری یافت نشد"
PLEASE_SHOW_QUESTIONS = "💡 هنوز سوالات متداول رو مطالعه نکردی ، اول اونارو بخون اگه مشکلت و راه حلش تو اونا نبود به پشتیبانی پیام بده ♥️"
# endregion 

# region ⇩ CONFIGURABLE STRINGS ⇩


class StringsVariableChangable:
    START_MENU = (
        "<b>🌟 به سامانه مدیریت سرویس‌های V2Ray خوش آمدید!</b>\n\n"
        "<b>▫️ جهت مشاهده امکانات از منوی زیر انتخاب نمایید:</b>"
    )
    RULES = (
        "<b>📜 قوانین استفاده</b>\n\n"
        "<b>1. هرگونه سوءاستفاده از سرویس ممنوع</b>\n"
        "<b>2. مسئولیت استفاده بر عهده کاربر</b>\n"
        "<b>3. محدودیت‌های فنی طبق پلن انتخابی اعمال می‌شود</b>"
    )
    HELP = (
        "<b>🆘 راهنمای سیستم</b>\n\n"
        "<b>• /start - راه‌اندازی ربات</b>\n"
        "<b>⚠️ جهت مشاهده راهنمای کامل به کانال ما مراجعه نمایید</b>"
    )
    MESSAGE_TO_SUPPORT_TEXT = (
        "<b>🎧 بخش پشتیبانی</b>\n\n"

        "<blockquote>❗️ لطفا قبل از ارتباط با پشتیبانی از لینک زیر سوالات متداول و مطالعه کنید و اگر جوابتون توی سوالات نبود به پشتیبانی پیام بدید</blockquote>\n"
        f"<a href='{QUESTION_URL}'><b>📝« سوالات متداول »</b></a>\n\n"

        "❎ لطفا مشکل خود را واضح و با ارائه جزییات ارسال بفرمایید."
    )

# endregion 
