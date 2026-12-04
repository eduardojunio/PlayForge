# PlayForge asset workflow

## Author an asset

Copy the [amber lantern example](../assets/amber_lantern/) to a new folder
under `assets/`. In `brief.json`,
set the subject, canvas size, origin, margin, color budget, art direction, and
review questions. Size the canvas for the asset's widest and tallest poses.
Every frame across every clip shares this canvas. Keep the same point on the
artwork aligned to the origin, measured from the top-left corner of the frame.

In `draw.py`, implement `draw_animations()`. Return a dictionary of named clips
with ordered `(Pillow RGBA image, duration_ms)` pairs and a playback mode of
`once` or `loop`. For example, the lantern wraps its one drawing as follows.

```python
def draw_animations():
    return {"idle": {"frames": [(_draw_lantern(), 100)], "playback": "once"}}
```

The renderer checks the size, RGBA mode, binary alpha, transparent margin, and
number of opaque colors of each frame. See the [spellbook generator](../assets/e_spellbook/draw.py) for an example
with multiple poses and clips.

## Inspect a render

Each run prints the manifest and preview paths in a new draft under `build/`.
Each clip has a game-ready `sheet.png` and two review files. Open `contact.png`
to inspect the poses in order and `preview.png` in an APNG-capable viewer to see
them play. Both show the art at 1× and 6× on dark and light backgrounds. Review
previews repeat, and a single-frame preview is a still image. The draft saves
the generator and brief used to render it.

## Export format

Read `animations.json` for the shared `size` and `origin` and the dictionary of
named `clips`. Each clip records its sheet path relative to the manifest,
playback mode, and frames. Each frame has a rectangle `[x, y, width, height]` in
sheet pixels and a duration in milliseconds.

The `once` playback mode means the clip plays through once and holds its last
frame. The `loop` mode repeats from the first frame.
