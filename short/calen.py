import datetime as dt

from PIL import Image, ImageDraw, ImageFont

date_str = dt.date.today()

yday = date_str.timetuple().tm_yday
year = date_str.year

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    no_of_day = 366
else:
    no_of_day = 365


##Magic Numbers
width = 1920
height = 2040
img_size = (width, height)


columns = 20
rows = 20
spacing = 20
left_margin = int(abs(1920 * 0.10))  # 10% of width
right_margin = int(abs(1920 * 0.05))  # 5% of width
top_margin = int(abs(2040 * 0.16))  # 16% of height
bottom_margin = int(abs(2040 * 0.10))  # 10% of height
play_area_width = width - left_margin - right_margin
play_area_height = height - top_margin - bottom_margin
play_area = min(play_area_width, play_area_height)
Sw = (play_area_width - (columns - 1) * spacing) / columns
Sh = (play_area_height - (rows - 1) * spacing) / rows

square_size = int(min(Sw, Sh))
progress = round(yday / no_of_day * 100, 2)
a = 1
img = Image.new("RGB", (img_size), "White")
img.save("calender.jpg")
print("Square size:", square_size)
print("Play area:", play_area_width, play_area_height)
print("Grid capacity:", columns * rows)
print("Expected columns:", columns)
print("Actual square size:", square_size)
with Image.open("calender.jpg") as im:
    draw = ImageDraw.Draw(im)
    draw.text(
        xy=(440, 100),
        text="Progress: " + str(progress) + "%",
        font=ImageFont.load_default(size=120),
        Bold=True,
        fill="Black",
    )
    draw.text(
        xy=(760, 230),
        text=str(no_of_day-yday) + " days left",
        font=ImageFont.load_default(size=60),
        fill="Black",
    )
for row in range(rows):
    for col in range(columns):
        if a > no_of_day:
            break

        x = left_margin + col * (square_size + spacing)
        y = top_margin + row * (square_size + spacing)

        if a < yday:
            fill_color = "Red"
        elif a == yday:
            fill_color = "Green"
        else:
            fill_color = "White"

        draw.rectangle(
            xy=[(x, y), (x + square_size, y + square_size)],
            outline="Black",
            width=3,
            fill=fill_color,
        )

        a += 1

    if a > no_of_day:
        break
im.save("C:/Users/Chinmay kolte/OneDrive/Pictures/progress/calender.jpg")
