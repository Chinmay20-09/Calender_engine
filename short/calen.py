import datetime as dt

from PIL import Image, ImageDraw, ImageFont

date_str = dt.date.today()

yday=date_str.timetuple().tm_yday
year=date_str.year

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    no_of_day=366
else:
    no_of_day=365
##Magic Numbers

img_size=(1920,2040)



progress= round(yday/no_of_day * 100,2)
a=1
img = Image.new("RGB",(img_size),"White")
with Image.open("calender.jpg") as im:
    draw= ImageDraw.Draw(im)
    draw.text(xy=(760,180),text="This year",font=ImageFont.load_default(size=80),fill="Black")
    for j in range(270, 1920-170, 80):  # Horizontal: width(i)
        for i in range(170, 2040 - 270, 80):  # Vertical: height(j)
            if a < yday:
                fill_color = "Red"
            elif a == yday:
                fill_color="Green"
                
            else:
                fill_color="White"
            draw.rectangle(
                xy=[(0 + i, 0 + j), (60 + i, 60 + j)],
                outline="Black",
                width=3,
                fill=fill_color,
            )
            a = a + 1
            print(a)
            if a == no_of_day+1:
                break
    
    im.save("calender.jpg")
    


    
    
