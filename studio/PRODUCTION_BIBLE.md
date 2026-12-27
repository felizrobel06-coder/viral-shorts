# Production Bible — Koi Anime Studio

## Visual target
Polished 2D anime short: expressive anime illustration, consistent character designs, clean linework, intentional cel shading, cinematic framing, detailed backgrounds, readable silhouettes and deliberate pose changes. Avoid flat vector cartoons, generic clip-art, Roblox aesthetics, static-image zooms as a substitute for animation, and code-drawn characters.

## Character continuity
- Each recurring character has one approved master reference sheet.
- Preserve face shape, eye design, hair silhouette/color, body proportions, clothing and accessories across every shot.
- Create expression and pose references from the master sheet; do not redesign shot-by-shot.
- Store references under studio/assets/characters/character-id/.
- A shot cannot enter animation until character identity is visually approved.

## Shot continuity
Every shot must state its spoken line, visible characters, exact action, required props, location, lighting, framing, start/end pose, intended movement, image prompt, negative prompt, references, duration and audio cues.

## Action-to-dialogue rule
The image and animation prompt must depict the literal action described by the corresponding line. If dialogue says an object is thrown, the storyboard must show the throw and the object in flight/impact. If an object is used, establish it visibly before use. No beat may be approved based on narration alone.

## Animation target
Prefer generated image-to-video clips with visible body, arm, head, hair, cloth and environmental motion while preserving identity. A static illustration with pan/zoom is not considered an animated shot.

## Review gates
1. Script: coherent story, hook, payoff and timing.
2. Character: approved model sheets.
3. Storyboard: every line has a matching visual action.
4. Animation: motion, identity and physical continuity.
5. Final: audio sync, subtitles, pacing and no missing assets.

## Export defaults
Shorts: 9:16, 720x1280 first; 1080x1920 only when assets and render budget allow. Use 24 or 30 fps depending on source clips. Voice clearly above music and effects; duck music under dialogue.
