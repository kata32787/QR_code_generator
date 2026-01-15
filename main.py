import qrcode

#prompt for input
url = input("Enter the URL to generate QR code: ")
#create qr object
qr = qrcode.QRCode(version=1, box_size=10, border=5)
qr.add_data(url)
qr.make(fit=True)
#create image
img = qr.make_image(fill_color="black", back_color="white")
img.save("qrcode.png")
print("QR code generated and saved as qrcode.png")
