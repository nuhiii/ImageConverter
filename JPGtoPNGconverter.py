import sys
import os
from PIL import Image

# grab the first and second argument using the sys module
jpgFolder = sys.argv[1]
pngFolder = sys.argv[2]

print(jpgFolder, pngFolder)

# check if New/ exists and if not, create it
if not os.path.exists(pngFolder):
    os.makedirs(pngFolder)

# loop through Pokedex, convert images to png, save to New folder
for filename in os.listdir(jpgFolder):
    img = Image.open(f'{jpgFolder}{filename}')
    # remove .jpg extension from filename so we can properly convert to .png extension
    clean_name = os.path.splitext(filename)[0]
    #print(clean_name)
    img.save(f'{pngFolder}{clean_name}.png', 'png')