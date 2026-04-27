from PIL import Image
img = Image.open(r"C:\Users\Анастасия\Downloads\noname.jpg")
nimg = img.crop((0, 100, img.width, img.height - 50))
nimg.save(r"C:\Users\Анастасия\Downloads\cropnoname.jpg")
