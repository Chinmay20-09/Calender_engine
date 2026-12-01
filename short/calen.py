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
width=1920
height=2040
img_size=(width, height)


columns=20
rows=20
spacing=20
left_margin=int(abs(1920 * 0.05))  # 5 of width
right_margin=int(abs(1920 * 0.05))  # 5% of width
top_margin=int(abs(2040 * 0.10))  # 10% of height
bottom_margin=int(abs(2040 * 0.10))  # 10% of height
play_area_width = width - left_margin - right_margin
play_area_height = height - top_margin - bottom_margin
play_area = min(play_area_width, play_area_height)
Sw=play_area_width/(columns -1) * spacing / columns
Sh=play_area_height/(rows -1) * spacing / rows
square_size = int(min(Sw, Sh))
progress= round(yday/no_of_day * 100,2)
a=1
img = Image.new("RGB",(img_size),"White")
img.save("calender.jpg")
with Image.open("calender.jpg") as im:
    draw= ImageDraw.Draw(im)
    draw.text(xy=(760,180),text="This year",font=ImageFont.load_default(size=80),fill="Black")
    for j in range(top_margin, height-left_margin, square_size + spacing):  # Horizontal: width(i)
        for i in range(left_margin, height - top_margin, square_size + spacing):  # Vertical: height(j)
            if a < yday:
                fill_color = "Red"
            elif a == yday:
                fill_color="Green"
                
            else:
                fill_color="White"
            draw.rectangle(
                xy=[(0 + i, 0 + j), (square_size + i, square_size + j)],
                outline="Black",
                width=3,
                fill=fill_color,
            )
            a = a + 1
            print(a)
            if a == no_of_day+1:
                break
    
    im.show()
    


    
    
