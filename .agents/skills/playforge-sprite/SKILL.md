---
name: playforge-sprite
description: Generate or revise an original static PlayForge pixel-art sprite with Python and Pillow, then render, inspect, and refine it against its asset brief.
---

# Generate a PlayForge sprite

1. For a new sprite, make an `assets/<asset_id>/` folder using lowercase letters, digits, and underscores. Use `assets/amber_lantern/brief.json` as the template. Record the user's subject, drawing constraints, and visible acceptance criteria. Use the example's 32×32 size, 2 px margin, and 16-color limit as defaults for single-tile props. For a revision, read the existing brief and update only requirements the user changed. Keep the agreed brief fixed during rendering and review.
2. Implement or update `assets/<asset_id>/draw.py` with a `draw()` function returning a Pillow RGBA image. Use existing PlayForge sprites as style references when requested. Draw the sprite with code at its target size.
3. From the project root, run `.venv/bin/python render.py <asset_id>`. If Pillow is missing, follow the setup in the project README. After every successful render, open the actual `preview.png` at the printed path with a local image-viewing tool. Review its 1× and 6× views on both backgrounds against the brief.
4. If a criterion fails, identify the visible issue and make a focused drawing edit. Compare the next preview with the previous one. Default to four render attempts for one sprite and stop early when the criteria pass. If visual review is unavailable, report that and deliver the technically validated draft when available.
5. Keep the best reviewed draft. If it was an earlier draft, restore its saved `draw.py` to the asset folder. Link the final generator, `sprite.png`, and `preview.png` and mention any unmet criteria.
