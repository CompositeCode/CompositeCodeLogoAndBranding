# Composite Code — Logo & Branding

The logo and brand assets for the **Composite Thrashing Code** organization.

<p align="center"><img src="logo/svg/compositecode-avatar.svg" width="200" alt="Composite Code logo"></p>

## The mark: "Fine Grain"

The logo is built around the *composite* in Composite Code, in its software sense:

- **The tiles** are a treemap, a square subdivided recursively into smaller parts. It shows the
  Composite pattern: a component is either a leaf or a container of components, all the way down.
  The blocks are the main shape of the mark.
- **The C** is a single tonal band running across the tiles. Wherever it crosses a tile, that tile
  shifts to a lighter shade of its own colour. It stands for a layer cutting across every component,
  like plies in a composite laminate. It's meant to be noticed second, after the tiles.

At favicon sizes the C fades out and the mark reads as the tile composition alone, which is intended.

## Colours

| Role | Base | C tint |
|---|---|---|
| Navy | `#14324a` | `#2f5677` |
| Teal | `#1f9e86` | `#5cc0aa` |
| Slate | `#2a5576` | `#4d7aa3` |
| Mint | `#7cc9b8` | `#b0e2d6` |
| Amber (accent) | `#f0a13a` | `#f8c77e` |

## Files

| File | Use |
|---|---|
| `logo/svg/compositecode-logo.svg` | The mark on a transparent background. This is the source of truth. |
| `logo/svg/compositecode-avatar.svg` | The mark on white, for avatars and profile pictures. |
| `logo/png/compositecode-avatar-{1000,500}.png` | GitHub org avatar / social profile pictures. |
| `logo/png/compositecode-logo-{512,256,64,32,16}.png` | App icons and favicons (transparent). |

To regenerate the PNGs after changing an SVG, run `tools/export.sh`. It needs `rsvg-convert`
(`brew install librsvg`).

## How we got here

Three rounds of exploration. Their concept sheets are in `concepts/`:

1. **Round 1:** five directions on "composite": Ply (laminate layers), Treemap (the Composite
   pattern), Compose (f ∘ g), Weave (carbon fibre) and Assembly (modules).
   ![Round 1](concepts/round1-concepts.png)
2. **Round 2:** Ply and Treemap combined six ways.
   ![Round 2](concepts/round2-ply-x-treemap.png)
3. **Round 3:** refinements of Carved Tile with the tiles in front and one faded C. **Fine Grain**
   was chosen.
   ![Round 3](concepts/round3-carved-tile.png)

The scripts in `tools/concepts_round*.py` generated the exploration artboards. They're kept for
reference only; the final mark lives in `logo/svg/`.
