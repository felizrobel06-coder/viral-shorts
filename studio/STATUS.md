# Studio Status

## Direction
Build a small anime production studio orchestrated by GitHub, not a programmatic cartoon renderer.

## Completed
- Asset-first production architecture and production bible
- Shot/action contract and asset manifest schema
- Provider research and cost-control policy
- Retired the old vector/Canvas renderer workflow; it no longer runs on pushes
- Added a manual, image-only fal.ai character-sheet workflow
- Added a pilot character prompt and generation script for the white-haired adult neighbor

## Current pilot stage
The next workflow can generate exactly one character-sheet image with `fal-ai/flux-2`. It requires the repository Actions secret `FAL_KEY`. No key value is stored in the repository. No generation has been triggered and no credits have been spent.

## Not yet implemented
- Image-to-video provider adapter
- Asset storage/upload pipeline beyond workflow artifacts
- Character-sheet approval process
- Storyboard contact-sheet generation and review
- Shot-level generation and retry workflow
- Voice, sound, final editor/mixer workflow

## Next validation milestone
1. Configure `FAL_KEY` in this repository's GitHub Actions secrets.
2. Manually run `Koi Studio — generate one character sheet`.
3. Inspect and approve the actual image.
4. Generate 2-3 storyboard frames.
5. Only then select and test one 3-5 second image-to-video provider.

## Important
The previous Canvas 2D renderer is a discarded technical experiment. Its workflow is retired. Do not reuse it to draw characters or simulate animation.
