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

# use os or pathlib module to grab the path to use the files in Pokedex and write to New
# loop through the entire Pokedex folder and use PIL to convert each img to PNG

# save the PNG images to the New/ folder