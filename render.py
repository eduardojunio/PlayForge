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


def validate_clips(clips: dict, brief: dict) -> None:
    """Check the animation contract before writing a draft."""
    if not isinstance(clips, dict) or not clips:
        raise ValueError("draw_animations() must return at least one named clip.")
    origin = brief["origin"]
    if len(origin) != 2 or any(
        type(coordinate) is not int or not 0 <= coordinate < extent
        for coordinate, extent in zip(origin, brief["size"])
    ):
        raise ValueError("Expected an integer origin inside the asset canvas.")
    for name, clip in clips.items():
        if not isinstance(name, str) or not re.fullmatch(r"[a-z0-9_]+", name):
            raise ValueError(f"Invalid clip name: {name!r}.")
        try:
            frames = clip["frames"]
            if not frames:
                raise ValueError("Expected at least one frame.")
            if clip["playback"] not in ("once", "loop"):
                raise ValueError("Playback must be 'once' or 'loop'.")
            for index, (frame, duration_ms) in enumerate(frames):
                try:
                    if not isinstance(frame, Image.Image):
                        raise TypeError("Expected a Pillow image.")
                    if type(duration_ms) is not int or duration_ms <= 0:
                        raise ValueError("Expected a positive integer duration in milliseconds.")
                    validate(frame, brief)
                except (TypeError, ValueError) as error:
                    raise ValueError(f"frame {index}: {error}") from error
        except (AttributeError, IndexError, KeyError, TypeError, ValueError) as error:
            raise ValueError(f"clip {name!r}: {error}") from error


def export_clips(output: Path, clips: dict, brief: dict) -> None:
    manifest = {}
    for name, clip in clips.items():
        clip_dir = output / "clips" / name
        clip_dir.mkdir(parents=True)
        frames = clip["frames"]
        width, height = frames[0][0].size
        sheet = Image.new("RGBA", (width * len(frames), height))
        durations = [duration for _, duration in frames]
        previews = [make_preview(frame) for frame, _ in frames]
        preview_width, preview_height = previews[0].size
        columns = min(3, len(frames))
        rows = (len(frames) + columns - 1) // columns
        contact = Image.new("RGB", (preview_width * columns, preview_height * rows))
        entries = []
        for index, ((frame, duration), preview) in enumerate(zip(frames, previews)):
            x = width * index
            sheet.paste(frame, (x, 0))
            contact.paste(preview, (index % columns * preview_width,
                                    index // columns * preview_height))
            entries.append({"rect": [x, 0, width, height], "duration_ms": duration})

        sheet_path = clip_dir / "sheet.png"
        sheet.save(sheet_path)
        contact.save(clip_dir / "contact.png")
        previews[0].save(
            clip_dir / "preview.png", save_all=True,
            append_images=previews[1:], duration=durations, loop=0,
        )
        manifest[name] = {
            "sheet": sheet_path.relative_to(output).as_posix(),
            "playback": clip["playback"],
            "frames": entries,
        }

    manifest = {"size": brief["size"], "origin": brief["origin"], "clips": manifest}
    (output / "animations.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )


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
        drawing = runpy.run_path(str(source_path))
        clips = drawing["draw_animations"]()
        validate_clips(clips, brief)
    except (OSError, TypeError, ValueError, KeyError) as error:
        parser.exit(1, f"{args.asset}: {error}\n")

    asset_build = ROOT / "build" / args.asset
    asset_build.mkdir(parents=True, exist_ok=True)
    output = Path(tempfile.mkdtemp(prefix="draft-", dir=asset_build))
    export_clips(output, clips, brief)
    for filename in ("draw.py", "brief.json"):
        (output / filename).write_bytes((asset_dir / filename).read_bytes())
    width, height = brief["size"]
    print(f"{width}×{height} RGBA, {len(clips)} clip(s)")
    print(f"Animations: {output / 'animations.json'}")
    for name in clips:
        print(f"Preview ({name}): {output / 'clips' / name / 'preview.png'}")


if __name__ == "__main__":
    main()
