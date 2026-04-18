from PIL import Image, ImageFilter
img = Image.open("otkr.jpg")
cropped = img.crop((10,20,180,300))
cropped.save('cropped_otrk.jpg')
