import os
import sys
import urllib.request
from pathlib import Path

import fal_client


def main() -> None:
    key = os.environ.get("FAL_KEY")
    if not key:
        raise SystemExit("Missing GitHub Actions secret: FAL_KEY. No generation request was sent.")

    prompt_path = Path("studio/pilot/characters/vecina.prompt.md")
    if not prompt_path.is_file():
        raise SystemExit(f"Missing prompt file: {prompt_path}")

    prompt = prompt_path.read_text(encoding="utf-8")
    print("Provider: fal.ai")
    print("Endpoint: fal-ai/flux-2")
    print("Stage: one character-sheet image only")
    print("Estimated public list rate: $0.012 per megapixel; actual billing depends on output size/account.")
    print("Submitting one image. No video generation will run.")

    result = fal_client.subscribe(
        "fal-ai/flux-2",
        arguments={
            "prompt": prompt,
            "image_size": "landscape_16_9",
            "num_images": 1,
            "enable_prompt_expansion": False,
            "enable_safety_checker": True,
        },
        with_logs=False,
    )

    images = result.get("images") or []
    if not images or not images[0].get("url"):
        raise SystemExit("Provider returned no image URL. Check the fal.ai response in the job logs.")

    output = Path("output/character-sheet-vecina.png")
    output.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(images[0]["url"], headers={"User-Agent": "KoiAnimeStudio/0.1"})
    with urllib.request.urlopen(request, timeout=90) as response:
        output.write_bytes(response.read())

    print(f"Saved generated character sheet to {output}")
    print("Review this image before creating storyboards or spending any video-generation credits.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        # Never print environment variables or request headers.
        print(f"Character-sheet generation failed: {type(exc).__name__}: {exc}", file=sys.stderr)
        raise
