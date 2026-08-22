import qrcode

name = "Nikhil"
url = "https://github.com/nikhilprajapati-world"

#Generates the qrcode
qr = qrcode.make(url)

#f-string
filename = f"{name}_github.png"

#save the qrcode to png file
qr.save(filename)

print(f"QRCode created for: {name}")
