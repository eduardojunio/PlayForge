---
name: playforge-sprite
description: Generate or revise original PlayForge pixel-art sprites and animation clips with Python and Pillow, then render, inspect, and refine them against the asset brief.
---

# Generate a PlayForge asset

1. For a new asset, make an `assets/<asset_id>/` folder using lowercase letters, digits, and underscores. Use `assets/amber_lantern/brief.json` as the template. Record the subject, drawing constraints, review criteria, canvas size, and pixel origin. Default to 32×32, a 2 px margin, and 16 colors for single-tile props. For animation, size the canvas for the widest and tallest poses. Every frame across every clip shares that canvas and origin. For a revision, read the existing brief and update only requirements affected by the request. Keep the agreed brief fixed during rendering and review.
2. Implement `draw_animations()` in `assets/<asset_id>/draw.py` using Pillow. Return named clips with ordered `(RGBA image, duration_ms)` pairs and `playback` set to `once` or `loop`. A static sprite is a single-frame clip. Draw each frame at its target size and keep the intended placement point aligned to the shared origin. Use existing assets as style references when requested. See the [asset workflow guide](../../../docs/asset-workflow.md) for the clip contract and export format.
3. From the project root, run `.venv/bin/python render.py <asset_id>`. If Pillow is missing, follow the setup in the [README](../../../README.md). After each successful render, open the generated previews and inspect the frames at 1× and 6× on both backgrounds. For multi-frame clips, use `contact.png` to inspect poses and play `preview.png` in an APNG-capable viewer to check timing, placement, and transitions. Check the last-to-first transition for looping clips.
4. If a criterion fails, make a focused edit and compare the new preview with the previous one. Default to four render attempts per asset and stop early when the criteria pass. If visual review or playback is unavailable, report the gap and deliver the technically validated draft when available.
5. Keep the best reviewed draft. If it was an earlier draft, restore its saved generator and brief. Link the generator, `animations.json`, and the relevant `sheet.png` and `preview.png` files. Mention any unmet criteria.
