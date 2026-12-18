# pip install qrcode[pil]
import qrcode
BASE = "https://YOUR-USERNAME.github.io/smartcampus/"   # your hosted address
for room in ["H301", "H302", "LIB", "CAF"]:                      # room ids from your sheet
    qrcode.make(f"{BASE}?id={room}").save(f"qr_{room}.png")
