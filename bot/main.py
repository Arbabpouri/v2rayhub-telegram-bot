import os
import asyncio
import logging
from settings.database import default_data
from apis.marzban import MarzbanClient
from cronjobs import *
from handlers import *


def check_db() -> bool:
    if not os.path.exists('database.db'):
        print('database not found')
        return False
    default_data()
    return True


async def check_apis() -> bool:
    check_marzban = await MarzbanClient().get_token()
    if not check_marzban:
        print("marzban error get token")
        return False
    return True


async def main_async():
    
    if not check_db():
        print('DB not found')
        return

    if not await check_apis():
        print('API check failed')
        return

    logging.basicConfig(
        filename="log.log",
        filemode="a",
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        level=logging.INFO
    )

    logger = logging.getLogger(__name__)
    print("Bot Runned")
    
    
    try:
        await client.start()
        await client.run_until_disconnected()
    except Exception as e:
        print(e)
        exit(0)
    finally:
        if client.is_connected:
            await client.disconnect()


if __name__ == '__main__':
    try:
        asyncio.run(main_async())
    except KeyboardInterrupt:
        print("Bot stopped by user")
    except Exception as e:
        print("Error in run bot:", e)
