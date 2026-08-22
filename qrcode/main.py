import qrcode

name = "Nikhil"
url = "https://github.com/nikhilprajapati-world"

qr = qrcode.make(url)

filename = f"{name}_github.png"
qr.save(filename)

print(f"QRCode created for: {name}")