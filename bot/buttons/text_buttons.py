from telethon import Button


class TextButtonsString:
    MY_ACCOUNT = "🗂 حساب کاربری"
    MY_SERVICES = "📦 سرویس های من"
    BUY_V2RAY_SERVICE = "🛒 خرید سرویس"
    TEST_SERVICE = "🧪 تست رایگان"
    DEPOSIT_PANEL = "💵 افزایش موجودی +"
    HELP = "📋 راهنما"
    CONTACT_US = "📨 پشتیبانی"
    CANCEL_USER = "🏠 بازگشت به منوی اصلی"


class TextButtons:

    START_MENU = (
        (
            Button.text(text=TextButtonsString.TEST_SERVICE, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.BUY_V2RAY_SERVICE, resize=True, single_use=True),
            Button.text(text=TextButtonsString.MY_SERVICES, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.MY_ACCOUNT, resize=True, single_use=True),
            Button.text(text=TextButtonsString.DEPOSIT_PANEL, resize=True, single_use=True),
        ),
        (
            Button.text(text=TextButtonsString.HELP, resize=True, single_use=False),
            Button.text(text=TextButtonsString.CONTACT_US, resize=True, single_use=False),
        ),
    )

    CANCEL_USER = (
        Button.text(text=TextButtonsString.CANCEL_USER, resize=True, single_use=True),
    )
    