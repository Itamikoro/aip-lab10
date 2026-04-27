from PIL import Image, ImageDraw, ImageFont

imgs = {
    "8 марта": "march8.jpg",
    "День рождения": "birthday.jpg",
    "9 мая": "may9.jpg",
    "день России": "dayrussia.png"
}

cel = input("К какому празднику нужна открытка? ")
n = input("Кого поздравим? ")

if cel in imgs:
    try:
        img = Image.open(imgs[cel]).convert("RGBA")
        txt = Image.new('RGBA', img.size, (255, 255, 255, 0))
        d = ImageDraw.Draw(txt)
        font = ImageFont.truetype("arialbd.ttf", 40)

        w, h = img.size
        x = w /4
        y = 100

        d.text((x, y), "happy " + cel + ", " + n, font=font, fill=(255, 255, 255, 255))
        wimg = Image.alpha_composite(img, txt)
        wimg.convert('RGB').save(r"C:\Users\Анастасия\Downloads\n9may.jpg")
    except FileNotFoundError:
        print("Файл с открыткой не найден")
else:
    print("У нас нет такой открытки(((")