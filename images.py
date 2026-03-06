from PIL import Image, ImageFilter

# img = Image.open('./Pokedex/pikachu.jpg')
#
# filtered_img = img.filter(ImageFilter.BLUR)
# filtered_img.save("blur.png", 'png')
#
# filtered_img1 = img.convert('L')
# filtered_img1.save("grey.png", 'png')
#
# filtered_img.show()
#
# resized_img = img.resize((300, 300))
# resized_img.save("resized.png", 'png')
#
# cropped_img = img.crop(box=(100, 100, 400, 400))
# cropped_img.save("cropped.png", 'png')

img = Image.open('./astro.jpg')
# print(img.size)
# new_img = img.resize((400, 400))
# new_img.save('thumbnail.jpg')
img.thumbnail((400, 200))
img.save('thumbnail1.jpg')
print(img.size)
