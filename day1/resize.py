from PIL import Image

img = Image.open("day1/lupang.jpg")
img = img.resize((300, 400))
img.show()

