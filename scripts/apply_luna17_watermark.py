#!/usr/bin/env python3
"""Apply the Luna17 watermark to a validated vertical tarot-card image.

The source file is never overwritten. The command rejects images that are not
2:3 unless --allow-nonstandard is provided explicitly.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

BRAND_TEXT = "Luna17"
EXPECTED_RATIO = 2 / 3
RATIO_TOLERANCE = 0.006
GOLD = (242, 212, 119, 238)
GOLD_BORDER = (212, 169, 40, 220)
PANEL = (9, 7, 15, 164)
SHADOW = (0, 0, 0, 210)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Aplica la marca Luna17 abajo a la derecha sin sobrescribir el original."
    )
    parser.add_argument("input", type=Path, help="Imagen fuente validada.")
    parser.add_argument("output", type=Path, help="Ruta de salida distinta de la fuente.")
    parser.add_argument(
        "--allow-nonstandard",
        action="store_true",
        help="Permite una relación distinta de 2:3; úsalo solo para material no perteneciente al mazo.",
    )
    return parser.parse_args()


def font_for(size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    candidates = (
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf",
    )
    for candidate in candidates:
        path = Path(candidate)
        if path.exists():
            return ImageFont.truetype(str(path), size=size)
    return ImageFont.load_default()


def save_image(image: Image.Image, destination: Path) -> None:
    suffix = destination.suffix.lower()
    if suffix not in {".png", ".webp", ".jpg", ".jpeg"}:
        raise ValueError("La salida debe ser PNG, WEBP o JPG.")
    destination.parent.mkdir(parents=True, exist_ok=True)
    if suffix in {".jpg", ".jpeg"}:
        background = Image.new("RGB", image.size, (255, 255, 255))
        background.paste(image, mask=image.getchannel("A"))
        background.save(destination, quality=95, optimize=True)
    elif suffix == ".webp":
        image.save(destination, format="WEBP", quality=95, method=6)
    else:
        image.save(destination, format="PNG", optimize=True)


def apply_watermark(source: Path, destination: Path, allow_nonstandard: bool) -> dict[str, object]:
    if not source.is_file():
        raise FileNotFoundError(f"No existe la imagen fuente: {source}")
    if source.resolve() == destination.resolve():
        raise ValueError("La salida debe ser una ruta distinta para conservar el original maestro.")

    with Image.open(source) as opened:
        image = opened.convert("RGBA")

    width, height = image.size
    ratio = width / height
    if not allow_nonstandard and abs(ratio - EXPECTED_RATIO) > RATIO_TOLERANCE:
        raise ValueError(
            f"La carta debe tener relación 2:3. Recibida: {width}x{height} ({ratio:.4f})."
        )

    font_size = max(20, round(height * 0.034))
    padding = max(14, round(width * 0.035))
    radius = max(8, round(width * 0.018))
    font = font_for(font_size)

    measure = ImageDraw.Draw(Image.new("RGBA", (1, 1)))
    box = measure.textbbox((0, 0), BRAND_TEXT, font=font, stroke_width=1)
    text_width = box[2] - box[0]
    text_height = box[3] - box[1]
    horizontal_pad = max(10, round(font_size * 0.46))
    vertical_pad = max(7, round(font_size * 0.30))
    panel_width = text_width + horizontal_pad * 2
    panel_height = text_height + vertical_pad * 2
    left = width - padding - panel_width
    top = height - padding - panel_height
    right = width - padding
    bottom = height - padding

    overlay = Image.new("RGBA", image.size, (0, 0, 0, 0))
    draw = ImageDraw.Draw(overlay)
    draw.rounded_rectangle((left, top, right, bottom), radius=radius, fill=PANEL, outline=GOLD_BORDER, width=max(1, round(font_size * 0.06)))
    text_x = left + horizontal_pad
    text_y = top + vertical_pad - box[1]
    draw.text((text_x + 1, text_y + 1), BRAND_TEXT, font=font, fill=SHADOW, stroke_width=1, stroke_fill=SHADOW)
    draw.text((text_x, text_y), BRAND_TEXT, font=font, fill=GOLD, stroke_width=1, stroke_fill=(29, 20, 35, 230))

    final = Image.alpha_composite(image, overlay)
    save_image(final, destination)
    return {
        "source": str(source),
        "output": str(destination),
        "size": {"width": width, "height": height},
        "ratio": round(ratio, 6),
        "watermark": {
            "text": BRAND_TEXT,
            "position": "bottom-right",
            "orientation": "right",
            "source_preserved": True,
        },
    }


def main() -> None:
    args = parse_args()
    result = apply_watermark(args.input, args.output, args.allow_nonstandard)
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
