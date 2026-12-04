from PIL import Image, ImageDraw


def _draw_lantern() -> Image.Image:
    image = Image.new("RGBA", (32, 32))
    pen = ImageDraw.Draw(image)

    outline = "#241922"
    bronze_shadow = "#4c2c30"
    bronze = "#804a32"
    brass = "#b67640"
    brass_light = "#e1a85f"
    dark_glass = "#a83d27"
    side_reflection = "#c25529"
    orange = "#e2732d"
    amber = "#ffa746"
    gold = "#ffd36e"
    flame_light = "#fff0b0"

    # The loop leaves a transparent opening above the cap.
    pen.polygon([(12, 8), (12, 5), (15, 2), (18, 2), (21, 5), (21, 8)], fill=outline)
    pen.line([(14, 6), (16, 4), (18, 4), (19, 5)], fill=brass_light)
    pen.polygon([(15, 7), (15, 6), (17, 5), (18, 6), (18, 7)], fill=(0, 0, 0, 0))

    # Broad front and narrow right face share a dark corner post.
    pen.polygon([(7, 11), (21, 11), (26, 13), (25, 24), (20, 27), (8, 27)], fill=outline)
    pen.polygon([(9, 13), (19, 13), (19, 23), (10, 23)], fill=dark_glass)
    pen.polygon([(10, 14), (18, 14), (18, 22), (11, 22)], fill=orange)
    pen.polygon([(14, 15), (16, 18), (16, 21), (12, 21), (12, 19)], fill=amber)
    pen.polygon([(14, 17), (15, 20), (13, 20)], fill=gold)
    pen.point((14, 20), fill=flame_light)
    pen.polygon([(22, 14), (24, 15), (23, 22), (21, 23)], fill=dark_glass)
    pen.line([(23, 16), (22, 19)], fill=side_reflection)
    pen.line([(8, 13), (9, 23)], fill=brass)
    pen.line([(20, 13), (20, 23)], fill=bronze)

    # The cap and foot flare beyond the window frame.
    pen.polygon([(5, 11), (10, 7), (19, 7), (26, 10), (27, 12), (20, 14), (6, 13)], fill=outline)
    pen.polygon([(7, 11), (11, 8), (19, 8), (25, 11), (20, 12)], fill=brass)
    pen.polygon([(19, 8), (25, 11), (20, 12), (18, 10)], fill=bronze)
    pen.line([(8, 11), (11, 9), (16, 9)], fill=brass_light)
    pen.line([(7, 12), (19, 13)], fill=bronze_shadow)
    pen.polygon([(8, 23), (20, 24), (25, 22), (27, 26), (22, 29), (7, 29), (5, 27)], fill=outline)
    pen.polygon([(9, 24), (20, 25), (24, 23), (25, 25), (21, 27), (7, 26)], fill=brass)
    pen.polygon([(20, 25), (24, 23), (25, 25), (21, 27), (21, 28)], fill=bronze)
    pen.line([(8, 26), (14, 26)], fill=brass_light)
    pen.line([(7, 28), (20, 28)], fill=bronze_shadow)

    return image


def draw_animations():
    return {"idle": {"frames": [(_draw_lantern(), 100)], "playback": "once"}}
