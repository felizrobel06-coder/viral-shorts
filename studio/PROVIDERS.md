# Generation Provider Adapters

The studio separates provider integrations from production logic.

## Required capabilities
- Image generation for character sheets, backgrounds, props and storyboard frames.
- Image-to-video generation for approved storyboard/reference images.
- Spanish speech generation.
- Optional music and sound-effect generation.

## Recommended low-cost pilot candidates (price snapshot: 2026-12-27)

A single API gateway is preferable for the first pilot so the user does not need several provider accounts. fal.ai is a candidate, not yet configured.

### Images
- FLUX.2 (fal endpoint `fal-ai/flux-2`): listed at $0.012 per megapixel. Suitable as a low-cost draft candidate. Reference editing and anime-style character consistency must be tested before production.
- FLUX 3 Klein: listed around $0.009 per 1K image. A cheaper draft candidate; verify endpoint and input schema before implementation.

### Image-to-video
- PixVerse V6 image-to-video: listed at $0.045/second; a 5-second test is approximately $0.23.
- Kling 2.5 Turbo Pro image-to-video: listed at $0.35 for 5 seconds.
- H3 Max Turbo image-to-video: listed at $0.04/second; a 5-second test is approximately $0.20.

These are public list prices and may change. A low price does not guarantee suitable anime motion, character continuity, or availability on the user's account. Compare only after the character sheet and storyboard are approved. Do not generate a video without explicit cost confirmation if the estimated charge exceeds the agreed pilot budget.

Pricing references:
- https://fal.ai/pricing
- https://fal.ai/models/fal-ai/flux-2
- https://fal.ai/explore/image-to-video-apis

## Configuration
- Store API credentials as repository Actions secrets (never in files, commits, prompts or logs).
- Candidate secret name: `FAL_KEY`.
- Keep model endpoint IDs configurable so providers can be replaced without rewriting production logic.
- Do not assume a secret exists in this repository because it exists in another repository.
- Missing secret: fail before making any billable request.
- Never silently fall back to code-drawn art or still-image zooms.

## Cost controls
1. Generate one character sheet.
2. Review and approve it before generating storyboard frames.
3. Generate 2-3 storyboard frames and review them.
4. Animate only one approved 3-5 second shot.
5. Cache successful assets and retry only failed stages.
6. Start at 720x1280; use low-cost image drafts where possible.
7. Print estimated cost and endpoint before every billable generation.

## Status
No provider has been connected or called yet. The candidates above are research only; no credits have been spent.
