import os
import qrcode
import qrcode.constants
from PIL import Image
from io import BytesIO
from settings.config import BG_QR_PATH


async def make_qrcode(content: str):
    
    try:
        file = BytesIO()
        file.name = "qrcode.PNG"
        qr = qrcode.QRCode(
            version=1,
            error_correction=qrcode.constants.ERROR_CORRECT_H,
            box_size=10,
            border=4,
        )
        qr.add_data(content)
        qr.make(fit=True)

        qr_img = qr.make_image(fill_color="black", back_color="white").convert('RGBA')

        if not os.path.exists(BG_QR_PATH):
            qr_img.save(file, format="PNG")
            file.seek(0)
            return file

        background = Image.open(BG_QR_PATH).convert('RGBA')

        qr_size = int(min(background.size) * 0.5) 
        qr_img = qr_img.resize((qr_size, qr_size))

        bg_w, bg_h = background.size
        qr_w, qr_h = qr_img.size
        pos = ((bg_w - qr_w) // 2, (bg_h - qr_h) // 2)

        background.paste(qr_img, pos, qr_img)
        background.save(file, format='PNG')
        file.seek(0)
        return file
    
    except Exception as e:
        print(e)
        return None
