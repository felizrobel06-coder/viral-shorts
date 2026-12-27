# Generation Provider Adapters

The studio separates provider integrations from production logic.

## Required capabilities
- Image generation for character sheets, backgrounds, props and storyboard frames.
- Image-to-video generation for approved storyboard/reference images.
- Spanish speech generation.
- Optional music and sound-effect generation.

## Configuration
Adapters read credentials from GitHub Actions secrets and provider/model names from workflow variables or project configuration. Never commit credentials.

## Initial setup status
No image-generation or image-to-video provider is declared configured by this specification. Inspect available credentials and choose providers the user can access and afford. Never silently fall back to code-drawn art or still-image zooms.

## Cost controls
Generate and review one character sheet before bulk generation. Generate storyboard stills before video clips. Animate only approved shots. Cache successful assets by prompt/version/reference hash. Retry only failed shots. Start with a short 720x1280 pilot.
