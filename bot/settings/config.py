# coded with Love by Mohammad Mahdi Arbabpouri


SESSION_NAME = "v2rayhub"
API_ID = 123
API_HASH = ""
BOT_USERNAME = "BaseTelegramBot"  # Without @, example: BaseTelegramBot
DEFAULT_ADMINS_USER_ID = {2056493966, 1211824258} # set data type
CREATOR_USER_ID = 2056493966
FACTORS_CHANNEL_ID = 2550202828
SUPPORT_USERNAME = "Jarrare" # without @, example Jarrae
REFERRAL_IMAGE_ADDRESS = r"./images/referral.png"
BG_QR_PATH = r"./images/qrbg.jpg"
TEXT_LONG = 3000
SHOW_FACTORS_LIMIT = 5
MESSAGE_TO_ADMIN_SLEEP_TIME = 10
QUESTION_URL = "t.me/ModernYar"
MARZBAN_BASE_API_URL = ""
MARZBAN_USERNAME = ""
MARZBAN_PASSWORD = ""
INBOUNDS = [
    "VLESS WS Header NoTLS",
    "VLESS TCP REALITY", 
    "VLESS TCP Header NoTLS info",
    "VMESS TCP NOTLS info",
]

class ConfigVariableChangable:
    SUPPORT_CHANNEL_URL = "t.me/ModernYar" # url form, not username
    ENTRY_PRIZE = 5000
    REFERRAL_BONUS = 1000
    CARD_INFO = (
        "6037-9999-9999-9999\n"
        "مجموعه مدرن یار"
    )
    TEST_V2RAY_VOLUME = 1  # GB
    TEST_V2RAY_DEADLINE = 1 # Day
    TEST_V2RAY_LIMIT = 3 # Day
    TEST_V2RAY_INBOUND = INBOUNDS[0]
    ACTIVE_DEACTIVE_TEST_V2RAY = True  # True -> Active, False -> DeActive
    ACTIVE_DEACTIVE_SELL_SERVICE = True  # True -> Active, False -> DeActive
    ACTIVE_DEACTIVE_DEPOSIT_CARD = True  # True -> Active, False -> DeActive
    MARZBAN_API_TOKEN = None
    