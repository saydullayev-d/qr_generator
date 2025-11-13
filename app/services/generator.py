import qrcode
import os

def generate(qr_text):
    qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_L,
    box_size=8,
    border=1,
    )
    qr.add_data(qr_text)
    qr.make(fit=True)

    img_path = "img.png"

    img = qr.make_image(fill_color="black", back_color="white")
    img.save(img_path)

    return img_path

def delete_img(path):
    os.remove(path)