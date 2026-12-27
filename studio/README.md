# Koi Anime Studio

An asset-first, AI-assisted anime production studio orchestrated by GitHub Actions.

## Non-negotiable principle
Code coordinates production; it does not draw the anime. Character art, backgrounds, props and storyboard frames must come from approved image-generation or artist-created visual assets. Motion must come from image-to-video generation or intentionally authored animation assets. Never replace artwork with SVG/Canvas characters, geometric puppets, emoji, or programmatic face drawing.

## Departments
1. Development: premise, hook, script, comedy/drama beats and timing.
2. Art direction: visual bible, character sheets, wardrobe, palette and location bible.
3. Storyboard: illustrated frame per shot, checked against the exact spoken line/action.
4. Asset production: character references, backgrounds, props and shot keyframes.
5. Animation: image-to-video per shot using approved references and keyframes.
6. Sound: Spanish voices, dialogue timing, SFX, ambience and music.
7. Editorial: shot assembly, subtitles, transitions, mix and export.
8. Quality control: inspect contact sheets and final video; reject mismatches, identity drift and frozen shots.

## GitHub's role
GitHub stores the production bible, scripts, shot manifests, prompts, approved assets or external asset references, provider adapters and workflow history. GitHub Actions orchestrates remote generation APIs and editing tools. The runner is not the artist.

## Provider policy
Use provider adapters and GitHub Actions secrets. Never hardcode API keys. Do not assume a provider is configured: stop with a clear message if required credentials are missing. Keep providers replaceable.

## First pilot
Produce a 20–30 second anime pilot from illustrated assets. Generate and review the character sheet and storyboard first. Only after approval, animate each shot. Do not spend video-generation credits on an unapproved storyboard.
