import qrcode

# Data you want to convert

data=input("enter your website name : ")

# Create QR Code

qr=qrcode.make(data)
    
# Save it as image

qr.save("anyname.png")
