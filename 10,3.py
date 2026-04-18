from PIL import Image, ImageDraw, ImageFont
cards = {
    "Новый год": "newyear.jpg",
    "8 Марта": "march8.jpg",
    "День победы": "may9.jpg",
    "День рождения": "hb.jpg"
}
choice = input("\nК какому празднику нужна открытка? ")
name = input("Введите имя того, кого хотите поздравить: ")

img = Image.open(cards[choice]).convert("RGB")
draw = ImageDraw.Draw(img)
font = ImageFont.truetype("arialbd.ttf", 60)
text = f"{name}, поздравляю!"
bbox = draw.textbbox((0, 0), text, font=font)
text_width = bbox[2] - bbox[0]
x = (img.width - text_width) // 2
y = 30
draw.text((x, y), text, font=font, fill=(255, 255, 255))
output_filename = f"greeting_{name}_{choice}.png"
img.save(output_filename)
img.show()