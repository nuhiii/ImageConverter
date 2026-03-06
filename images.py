from PIL import Image, ImageFilter

img = Image.open('./Pokedex/pikachu.jpg')

filtered_img = img.filter(ImageFilter.BLUR)
filtered_img.save("blur.png", 'png')

filtered_img1 = img.convert('L')
filtered_img1.save("grey.png", 'png')
