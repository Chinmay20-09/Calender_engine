import datetime as dt

from PIL import Image, ImageDraw, ImageFont

date_str = dt.date.today()

yday=date_str.timetuple().tm_yday
year=date_str.year

no_of_day=365

progress= round(yday/no_of_day * 100,2)
a=0
img = Image.new("RGB",(1920,2040),"White")
img.save("calender.jpg")
with Image.open("calender.jpg") as im:
    draw= ImageDraw.Draw(im)
    for i in range(1,2040-230,230):
        for j in range(1,1920-230,230):
         draw.rectangle(xy=[(0+i,0+j),(200+i,200+j)],outline="Black",width=30)
         a=a+1
    print(a)
    im.show()
    


    
    
