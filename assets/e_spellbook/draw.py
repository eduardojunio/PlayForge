from PIL import Image, ImageDraw


def _draw_closed():
    image = Image.new("RGBA", (32, 32))
    art = ImageDraw.Draw(image)

    ink = "#170f23"
    shadow = "#2a1939"
    leather = "#482451"
    seam = "#693465"
    violet = "#995181"
    rose = "#c17b9d"
    bronze = "#56404a"
    brass = "#947053"
    gold = "#ceaa73"
    paper = "#ae8b76"
    cream = "#e2bd95"
    deep_teal = "#234949"
    teal = "#368477"
    mint = "#71c49d"
    glow = "#cbf4bd"

    # Wisps curl behind the cover.
    art.line([(23, 7), (23, 5), (25, 3), (25, 2)], fill=deep_teal)
    art.line([(23, 6), (24, 4), (25, 4)], fill=teal)
    art.point((24, 4), fill=mint)
    art.line([(26, 11), (28, 9), (28, 7), (29, 6)], fill=deep_teal)
    art.line([(27, 10), (28, 8)], fill=teal)
    art.point((28, 8), fill=mint)
    art.line([(5, 25), (3, 25), (2, 27), (2, 28)], fill=deep_teal)
    art.point((3, 26), fill=teal)

    # Rear board and fore edge, beneath the front cover.
    art.polygon([(4, 23), (22, 17), (29, 21), (28, 25), (12, 29),
                 (8, 29), (4, 26)], fill=ink)
    art.line([(6, 26), (9, 28), (12, 28), (27, 24)], fill=seam)
    art.polygon([(8, 23), (26, 19), (28, 21), (27, 23), (11, 27),
                 (8, 26)], fill=paper)
    art.line([(10, 25), (12, 25), (27, 21)], fill=cream)
    art.line([(12, 26), (18, 25), (20, 24)], fill=brass)
    art.line([(23, 24), (26, 23)], fill=brass)

    # Leather boards and raised spine.
    art.polygon([(8, 4), (21, 3), (23, 5), (28, 18), (28, 20),
                 (12, 25), (8, 26), (4, 24), (4, 19), (6, 7)], fill=ink)
    art.polygon([(9, 5), (21, 4), (22, 5), (27, 19), (11, 24),
                 (8, 23), (7, 21)], fill=leather)
    art.polygon([(11, 6), (20, 5), (22, 8), (25, 18), (12, 22),
                 (9, 21)], fill=shadow)
    art.line([(11, 6), (20, 5), (22, 8)], fill=seam)
    art.line([(25, 18), (12, 22), (9, 21)], fill=seam)
    art.polygon([(8, 5), (10, 6), (8, 19), (8, 22), (10, 24),
                 (8, 25), (5, 23), (5, 19), (7, 7)], fill=seam)
    art.line([(8, 7), (6, 19), (6, 22)], fill=violet)
    art.line([(6, 11), (8, 12)], fill=ink)
    art.line([(6, 12), (8, 13)], fill=rose)
    art.line([(5, 18), (7, 19)], fill=ink)
    art.line([(5, 19), (7, 20)], fill=violet)

    # Tarnished corners and a small locking clasp.
    art.line([(10, 8), (10, 6), (13, 5)], fill=brass)
    art.point((10, 6), fill=gold)
    art.line([(19, 4), (21, 4), (22, 6)], fill=brass)
    art.point((21, 4), fill=gold)
    art.line([(10, 22), (11, 23), (14, 22)], fill=brass)
    art.point((11, 23), fill=gold)
    art.polygon([(24, 17), (26, 16), (28, 18), (28, 20),
                 (25, 21), (24, 20)], fill=bronze)
    art.line([(24, 19), (24, 17), (26, 17), (27, 18)], fill=brass)
    art.point((25, 17), fill=gold)
    art.point((26, 19), fill=ink)

    # Engraved oval and illuminated letter.
    art.line([(11, 12), (13, 9), (16, 8), (19, 8), (22, 11),
              (23, 14), (22, 17), (19, 19), (15, 20), (12, 18),
              (11, 16), (11, 12)], fill=seam)
    art.line([(12, 11), (14, 9)], fill=violet)
    art.line([(20, 18), (22, 16)], fill=violet)
    art.line([(16, 7), (17, 6), (18, 7)], fill=brass)
    art.point((15, 21), fill=brass)
    art.polygon([(13, 11), (18, 10), (20, 11), (20, 12), (16, 13),
                 (16, 14), (19, 13), (20, 14), (20, 15), (16, 16),
                 (16, 17), (20, 16), (21, 17), (21, 18), (14, 19),
                 (13, 18)], fill=deep_teal)
    art.line([(14, 11), (14, 17)], fill=mint, width=2)
    art.line([(14, 11), (18, 10)], fill=glow)
    art.line([(14, 14), (17, 13)], fill=glow)
    art.line([(14, 17), (19, 16)], fill=glow)
    art.point((19, 10), fill=mint)
    art.point((18, 13), fill=mint)
    art.point((13, 10), fill=teal)
    art.point((20, 14), fill=teal)
    art.point((11, 15), fill=teal)

    return image


def draw_animations():
    closed = Image.new("RGBA", (44, 32))
    closed.paste(_draw_closed(), (12, 0))
    poses = [
        (closed, 160),
        (_opening_pose(33, 26, 10, True), 100),
        (_opening_pose(22, 20, 2, True), 85),
        (_opening_pose(11, 8, 4, False), 100),
        (_opening_pose(5, 3, 9, False), 330),
    ]
    return {
        "open": {"frames": poses, "playback": "once"},
        "close": {
            "frames": [(frame, duration) for (frame, _), duration in
                       zip(reversed(poses), (100, 85, 65, 70, 180))],
            "playback": "once",
        },
    }


def _opening_pose(top_x, bottom_x, top_y, show_front):
    image = Image.new("RGBA", (44, 32))
    art = ImageDraw.Draw(image)
    ink, shadow, leather = "#170f23", "#2a1939", "#482451"
    seam, violet = "#693465", "#995181"
    bronze, brass, gold = "#56404a", "#947053", "#ceaa73"
    paper, cream = "#ae8b76", "#e2bd95"
    deep_teal, teal, mint, glow = "#234949", "#368477", "#71c49d", "#cbf4bd"

    # The rear board stays planted while the front board swings about the spine.
    art.polygon([(21, 6), (33, 4), (40, 20), (40, 24), (24, 29),
                 (20, 29), (16, 26), (17, 17)], fill=ink)
    art.line([(18, 26), (21, 28), (24, 28), (39, 24)], fill=seam)
    art.polygon([(21, 8), (33, 6), (39, 21), (39, 23), (23, 27),
                 (19, 25)], fill=paper)
    art.line([(23, 26), (38, 22)], fill=brass)
    art.polygon([(22, 8), (32, 6), (38, 21), (23, 25)], fill=cream)
    art.line([(25, 10), (31, 9), (33, 13)], fill=brass)
    art.line([(29, 14), (33, 13), (35, 17), (32, 20), (28, 17), (29, 14)], fill=teal)
    art.line([(29, 16), (34, 16)], fill=mint)
    art.point((32, 16), fill=glow)
    art.line([(26, 22), (32, 20)], fill=brass)
    art.point((34, 20), fill=brass)

    hinge_top, hinge_bottom = (20, 6), (19, 24)
    outer_top, outer_bottom = (top_x, top_y), (bottom_x, top_y + 15)

    # Draw on the moving board in normalized coordinates so details follow its edge.
    def board_point(across, down):
        left_x = hinge_top[0] + (hinge_bottom[0] - hinge_top[0]) * down
        left_y = hinge_top[1] + (hinge_bottom[1] - hinge_top[1]) * down
        right_x = outer_top[0] + (outer_bottom[0] - outer_top[0]) * down
        right_y = outer_top[1] + (outer_bottom[1] - outer_top[1]) * down
        return round(left_x + (right_x - left_x) * across), round(left_y + (right_y - left_y) * across)

    def line(points, color):
        art.line([board_point(*point) for point in points], fill=color)

    art.polygon([hinge_top, outer_top, outer_bottom, hinge_bottom],
                fill=leather, outline=ink)
    line([(0.15, 0.18), (0.87, 0.13), (0.87, 0.88), (0.15, 0.86)], violet)
    if show_front:
        line([(0.74, 0.33), (0.34, 0.30), (0.32, 0.70), (0.77, 0.68)], mint)
        line([(0.34, 0.49), (0.65, 0.50)], glow)
    else:
        art.polygon([board_point(*point) for point in
                     [(0.14, 0.16), (0.87, 0.14), (0.85, 0.83), (0.14, 0.86)]],
                    fill=paper)
        line([(0.2, 0.22), (0.77, 0.21), (0.76, 0.77), (0.2, 0.78)], cream)
        line([(0.29, 0.36), (0.57, 0.35)], bronze)
        line([(0.32, 0.51), (0.64, 0.49)], bronze)
        line([(0.29, 0.66), (0.51, 0.65)], bronze)
        art.point(board_point(0.87, 0.87), fill=gold)
        art.line([(32, 15), (31, 12), (33, 9), (33, 7)], fill=teal)
        art.line([(33, 10), (34, 8)], fill=mint)
        art.point((36, 7), fill=glow)
        art.point((29, 11), fill=mint)

    art.line([hinge_top, (18, 18), hinge_bottom], fill=shadow, width=2)
    art.line([(20, 8), (19, 17), (19, 23)], fill=seam)
    return image
