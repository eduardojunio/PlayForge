# PlayForge asset workflow

## Author an asset

Create a folder under `assets/` and use the [amber lantern brief](../assets/amber_lantern/brief.json)
as a template. Set the subject, canvas size, origin, margin, color budget, art
direction, and review questions. Size the canvas for the asset's widest and
tallest poses. Every frame across every clip shares this canvas. Define what
the origin represents, such as the character's ground position, and measure it
from the top-left corner of the frame.

### Use ImageGen as a visual reference

1. **Pick a visual question.** Use ImageGen when the brief leaves a design
   decision that is easier to judge visually. Explore the silhouette of a
   prop, the lighting on a material, the angle of a tile edge, or the motion
   of an effect. Give each input reference a role when useful. For example,
   one can show the projection and another the material. For a shape you can
   already describe in a few Pillow primitives, start drawing directly.
2. **Choose what to carry into the sprite.** View the reference alongside the
   brief at the intended game scale. Record a few traits the sprite should
   preserve, such as a broad front face and narrow side plane, a bright upper
   rim, or an opening that stays readable against both backgrounds. Keep the
   selected ImageGen image for comparison. Simplify details that compete with
   those traits in the target pixel grid.
3. **Draw the sprite at native resolution in Pillow.** Start with the
   silhouette and main planes, then add the shapes and pixel clusters that
   communicate the material and lighting. Use named colors and meaningful
   parts so that a visual correction can be made in one place. The generator
   creates the final pixels from drawing instructions. The generated image
   serves as the visual reference for those decisions.
4. **Compare and refine.** Render a draft, then compare it side by side with
   the reference using the traits recorded in step 2. At 1×, check whether
   the silhouette, angle, and material read on both backgrounds. At 6×,
   locate the shape or shade that caused a mismatch. Make a focused change in
   Pillow and render again. A draft is ready when the selected traits read at
   game size and the brief's review criteria pass.

### Apply the same workflow to motion

Use a generated pose or rough sequence to explore a motion that is hard to
picture. Identify what moves, what stays anchored, and which parts overlap
at important points in the motion. Build those poses in Pillow on the shared
canvas and origin. For motion with a clear pivot or repeated movement, reuse
the drawing instructions with pose parameters. The
[spellbook generator](../assets/e_spellbook/draw.py) uses a fixed hinge and
moves the cover details with the board. For a pose where the silhouette or
overlap changes substantially, draw the changed shapes directly in Pillow.
Compare the rendered poses to the motion reference, then judge timing and
in-betweens in playback.

### Connect the drawing to the renderer

In `draw.py`, implement `draw_animations()`. Return a dictionary of named clips
with ordered `(Pillow RGBA image, duration_ms)` pairs and a playback mode of
`once` or `loop`. The [lantern generator](../assets/amber_lantern/draw.py)
wraps its Pillow drawing in a single-frame clip.

```python
def draw_animations():
    return {"idle": {"frames": [(_draw_lantern(), 100)], "playback": "once"}}
```

The renderer checks the size, RGBA mode, binary alpha, transparent margin, and
number of opaque colors of each frame. Check visual alignment during review.

## Inspect a render

Each run prints the manifest and preview paths in a new draft under `build/`.
Each clip has a game-ready `sheet.png` and two review files. Open `contact.png`
to inspect the poses in order and `preview.png` in an APNG-capable viewer to see
them play. Both show the art at 1× and 6× on dark and light backgrounds. Review
previews repeat, and a single-frame preview is a still image. Check the
last-to-first transition for loops. The draft saves the generator and brief
used to render it. Keep the selected reference and comparison notes with the
authoring files so later revisions can use the same visual target.

## Export format

Read `animations.json` for the shared `size` and `origin` and the dictionary of
named `clips`. Each clip records its sheet path relative to the manifest,
playback mode, and frames. Each frame has a rectangle `[x, y, width, height]` in
sheet pixels and a duration in milliseconds.

The `once` playback mode means the clip plays through once and holds its last
frame. The `loop` mode repeats from the first frame.
