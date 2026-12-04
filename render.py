import argparse
import json
from pathlib import Path
import re
import runpy
import tempfile

from PIL import Image


ROOT = Path(__file__).resolve().parent


def validate(sprite: Image.Image, brief: dict) -> int:
    if sprite.mode != "RGBA" or sprite.size != tuple(brief["size"]):
        raise ValueError(f"Expected RGBA at {brief['size']}, got {sprite.mode} at {sprite.size}.")

    alpha = sprite.getchannel("A")
    histogram = alpha.histogram()
    if sum(histogram[1:255]) or not histogram[0] or not histogram[255]:
        raise ValueError("Use only fully opaque and fully transparent pixels, with some of each.")

    left, top, right, bottom = alpha.getbbox()
    margin = min(left, top, sprite.width - right, sprite.height - bottom)
    if margin < brief["min_margin"]:
        raise ValueError(f"Expected at least {brief['min_margin']}px of margin, got {margin}px.")

    colors = sprite.getcolors(maxcolors=sprite.width * sprite.height)
    visible_colors = sum(color[3] == 255 for _, color in colors)
    if visible_colors > brief["max_colors"]:
        raise ValueError(f"Expected at most {brief['max_colors']} colors, got {visible_colors}.")
    return visible_colors


def make_preview(sprite: Image.Image) -> Image.Image:
    zoom = sprite.resize((sprite.width * 6, sprite.height * 6), Image.Resampling.NEAREST)
    padding = 12
    row_width = sprite.width + zoom.width + padding * 3
    row_height = zoom.height + padding * 2
    backgrounds = ("#3c3842", "#b9a98e")
    preview = Image.new("RGB", (row_width, row_height * len(backgrounds)))

    for index, background in enumerate(backgrounds):
        row = Image.new("RGBA", (row_width, row_height), background)
        row.alpha_composite(sprite, (padding, (row_height - sprite.height) // 2))
        row.alpha_composite(zoom, (sprite.width + padding * 2, padding))
        preview.paste(row.convert("RGB"), (0, index * row_height))
    return preview


def main() -> None:
    parser = argparse.ArgumentParser(description="Render and validate an original pixel-art sprite.")
    parser.add_argument("asset", help="Folder name under assets/, such as amber_lantern")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-z0-9_]+", args.asset):
        parser.error("use lowercase letters, digits, and underscores for the asset name")

    asset_dir = ROOT / "assets" / args.asset
    source_path = asset_dir / "draw.py"
    try:
        brief = json.loads((asset_dir / "brief.json").read_text(encoding="utf-8"))
        sprite = runpy.run_path(str(source_path))["draw"]()
        if not isinstance(sprite, Image.Image):
            raise TypeError("draw() must return a Pillow image.")
        count = validate(sprite, brief)
    except (OSError, TypeError, ValueError, KeyError) as error:
        parser.exit(1, f"{args.asset}: {error}\n")

    asset_build = ROOT / "build" / args.asset
    asset_build.mkdir(parents=True, exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix="draft-", dir=asset_build))
    sprite.save(output / "sprite.png")
    make_preview(sprite).save(output / "preview.png")
    (output / "draw.py").write_bytes(source_path.read_bytes())
    print(f"{sprite.width}×{sprite.height} RGBA, {count} opaque colors")
    print(f"Sprite:  {output / 'sprite.png'}")
    print(f"Preview: {output / 'preview.png'}")


if __name__ == "__main__":
    main()
