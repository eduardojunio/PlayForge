# PlayForge sprite workshop

Generate original pixel-art sprites for a tile-based fantasy RPG with Python and Pillow. The first example is a 32×32 brass miner's lantern drawn with polygons, lines, and individual pixels.

## Render an asset

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py amber_lantern
```

Each successful run prints the path to a new draft under `build/amber_lantern/`. Open `preview.png` to see the sprite at 1× on the left and 6× on the right, on both dark and light backgrounds. Use `sprite.png` in the game. The draft also saves a copy of the drawing code so an earlier version can be restored.

To add a sprite, copy `assets/amber_lantern/` to a new folder under `assets/`. Set the subject, dimensions, margin, color budget, art direction, and review questions in `brief.json`. Implement `draw()` in `draw.py` to return a Pillow image. The renderer checks its dimensions, RGBA mode, binary alpha, transparent margin, and number of opaque colors.

## Generate a sprite in Codex

Open a Codex chat in PlayForge and enter a prompt like this:

> $playforge-sprite Create a 32×32 iron key with a worn blue ribbon. Match the lantern's lighting and viewing angle.

The [project skill](.agents/skills/playforge-sprite/SKILL.md) tells Codex to write the brief and drawing code, run the renderer, and inspect and refine the sprite. Codex returns links to the generator, game-ready PNG, and preview. To revise a sprite, invoke the skill again and name the asset and the change you want.

Start with a few single-tile props from the same environment. Once you have a set that looks consistent side by side, use those sprites as your style references for future briefs. If you need unattended batches, the same renderer can serve as the render step in a controller that sends each preview to a vision-capable reviewer and passes its feedback back to the coding agent.
