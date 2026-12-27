# Studio Status

## Direction
Build a small anime production studio orchestrated by GitHub, not a programmatic cartoon renderer.

## Completed
- Asset-first production architecture and production bible
- Shot/action contract and asset manifest schema
- Provider requirements and cost-control policy
- Retired the old vector/Canvas renderer workflow: it no longer runs on pushes and cannot produce misleading anime renders

## Not yet implemented
- Image-generation provider adapter
- Image-to-video provider adapter
- Provider credentials in this repository (presence not assumed)
- Asset storage/upload pipeline
- Character-sheet approval process
- Storyboard contact-sheet review
- Shot-level generation and retry workflow
- Final editor/mixer workflow

## Next validation milestone
Generate one approved character sheet, then 2-3 illustrated storyboard frames, and only then one 3-5 second image-to-video clip. Review the actual images and MP4 before enabling full production.

## Important
The previous Canvas 2D renderer is a discarded technical experiment. Its workflow is retired. Do not reuse it to draw characters or simulate animation.
