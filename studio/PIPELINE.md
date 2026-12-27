# Production Pipeline Contract

## Inputs
Each project contains project.json, script.md, characters.json, shots.json, versioned prompts and an assets folder.

## A — Story development
Generate a fresh premise and script. The story agent may change the story; it must not inherit a previous story by default. Validate duration, dialogue length and ending.

## B — Art development
Generate a character model sheet and visual bible. User approval is required before generating a full storyboard when characters are new.

## C — Storyboard generation
Generate actual illustrated images for each shot using an image-generation provider. Do not create storyboard panels by drawing characters in code. Produce a contact sheet for review.

## D — Shot animation
For each approved shot, call a configured image-to-video provider with the approved storyboard image, character references, motion prompt, duration and aspect ratio. Save returned video clips as assets. Do not synthesize character animation with Canvas/SVG.

## E — Voice and sound
Generate narration/dialogue, align subtitle segments to audio, create/select sound effects, and mix voice above music/effects.

## F — Edit and export
Use FFmpeg for technical editing only: concatenate/trim clips, transitions, subtitles, audio mixing, resize and encode. Do not use FFmpeg to fake character animation from stills.

## G — Quality control
Create contact sheets and a low-resolution review export. Check every shot against its line/action and reference sheet. Reject and regenerate failed shots before final export.

## Failure behavior
Missing secret: stop before spending credits and print the exact secret name. Provider error: preserve completed assets and report failed stage. Character drift: reject affected shot and retry with approved references. Dialogue/action mismatch: reject storyboard/clip; do not silently rewrite narration. Never mark a render approved solely because workflow exited successfully.
