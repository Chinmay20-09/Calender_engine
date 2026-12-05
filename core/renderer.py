from PIL import Image, ImageDraw, ImageFont


def render_plain(img_size, img_path):
    with Image.new("RGB", img_size, "White") as im:
        im.save(img_path)

def render_calender(a,img_path, square_size, left_margin, top_margin, spacing, columns, rows, yday, no_of_day, progress):
    
    with Image.open(img_path) as im:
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
        text=str(no_of_day - yday) + " days left",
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
    im.save(img_path)
