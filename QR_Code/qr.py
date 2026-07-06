import qrcode as qr

img = qr.make("https://github.com/AjayPatil2313")
img.save("Github_profile.png")