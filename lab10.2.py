from PIL import Image

imgs = {
    "8 марта": "march8.jpg",
    "День рождения": "birthday.jpg",
    "9 мая": "may9.jpg",
    "день России": "dayrussia.png",
}

cel = input("К какому празднику нужна открытка? ")

if cel in imgs:
    try:
        img = Image.open(imgs[cel])
        img.show()
    except FileNotFoundError:
        print("Файл с открыткой не найден")
else:
    print("У нас нет такой открытки(((")