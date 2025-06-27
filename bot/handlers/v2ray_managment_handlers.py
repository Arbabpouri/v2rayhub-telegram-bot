# region imports

from telethon.events import CallbackQuery, NewMessage, StopPropagation
from buttons.inline_buttons import InlineButtonsData, InlineButtons
from buttons.text_buttons import TextButtons, TextButtonsString
from functions.filters_functions import filter_user_move, filter_admin_move
from settings.client import client
from settings.database import SessionLocal, UserModel
from settings.strings import SELECT

# endregion

# region CallbackQuery Handlers


# CallbackQuery handler, open panel for edit v2ray plans, prices, ...
@client.on(event=CallbackQuery(data=InlineButtonsData.V2RAY_MANAGMENT, func=filter_admin_move))
async def config_text_panel(event: CallbackQuery.Event) -> None:
    
    try:
    
        await event.edit(SELECT, buttons=InlineButtons.V2RAY_MANAGMENT)
        
    finally:
        raise StopPropagation


# endregion



# region NewMessage Handlers


# endregion
