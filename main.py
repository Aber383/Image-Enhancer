from PIL import Image, ImageFilter, ImageEnhance
import os
path ='./imgs'
pathOut='./editedImgs'
if not os.path.exists(pathOut):
    os.makedirs(pathOut)
for filename in os.listdir(path):
    img=Image.open(f"{path}/{filename}")
    edit = img.filter(ImageFilter.SHARPEN) 
    edit = ImageEnhance.Color(edit).enhance(1.2)
    clean_name=os.path.splitext(filename)[0]
    edit.save(f'{pathOut}/{clean_name}_edited.jpg')
    