import os

from dotenv import load_dotenv

from core.date_utlis import get_date_info
from core.renderer import render_calender

load_dotenv()

width_value = os.getenv("img_width")
height_value = os.getenv("img_height")
if width_value is None or height_value is None:
    raise ValueError("Configure img_width and img_height in .env file")

try:
    width = int(width_value)
    height = int(height_value)
except ValueError as exc:
    raise ValueError("img_width and img_height must be integers") from exc

img_size = (width, height)


columns = 20
rows = 20
spacing = 20
left_margin = int(abs(width * 0.10))  # 10% of width
right_margin = int(abs(width * 0.05))  # 5% of width
top_margin = int(abs(height * 0.16))  # 16% of height
bottom_margin = int(abs(height * 0.10))  # 10% of height
play_area_width = width - left_margin - right_margin
play_area_height = height - top_margin - bottom_margin
play_area = min(play_area_width, play_area_height)
Sw = (play_area_width - (columns - 1) * spacing) / columns
Sh = (play_area_height - (rows - 1) * spacing) / rows

square_size = int(min(Sw, Sh))
yday, no_of_day, year, progress = get_date_info()
a = 1
img_path = os.getenv("img_path")
print("Square size:", square_size)
print("Play area:", play_area_width, play_area_height)
print("Grid capacity:", columns * rows)
print("Expected columns:", columns)
print("Actual square size:", square_size)

render_calender(img_size,a, img_path, square_size, left_margin, top_margin, spacing, columns, rows, yday, no_of_day, progress)