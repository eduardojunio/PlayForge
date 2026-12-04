# PlayForge sprite workshop

Generate original pixel-art assets for a tile-based fantasy RPG with Python and
Pillow. Every asset exports named clips. A static prop uses a single-frame clip.

## Quick start

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python render.py amber_lantern
```

The renderer prints the paths to the manifest and previews in a new draft under
`build/`.

## Use with Codex

Open a Codex chat in PlayForge and invoke the
[PlayForge sprite skill](.agents/skills/playforge-sprite/SKILL.md).

> $playforge-sprite Create a 32×32 iron key with a worn blue ribbon. Match the
> lantern's lighting and viewing angle.

For an animation, describe the clips and how they should move. For a revision,
name the asset and describe the change.

See the [asset workflow guide](docs/asset-workflow.md) for authoring clips,
reviewing previews, and understanding the export format.
