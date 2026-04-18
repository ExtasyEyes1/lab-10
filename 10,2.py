from PIL import Image
cards = {
    "Новый год": "newyear.jpg",
    "8 Марта": "march8.jpg",
    "День победы": "may9.jpg",
    "День рождения": "hb.jpg"
}
choice = input("\nК какому празднику нужна открытка? ")
if choice in cards:
        img = Image.open(cards[choice])
        img.show()
        print(f"Открытка для праздника '{choice}' открыта")
else:
    print("Такой праздник не найден в списке")
