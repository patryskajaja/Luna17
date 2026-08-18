#!/usr/bin/env python3
"""Create a mechanical validation report for a Luna17 tarot-card asset.

This script verifies technical properties only. It intentionally does not claim
that a visual review, character-identity review, copyright review, or text-artifact
review has been completed; those require an explicit human inspection.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

from PIL import Image

ALLOWED_SUFFIXES = {".png", ".webp", ".jpg", ".jpeg"}
EXPECTED_RATIO = 2 / 3
RATIO_TOLERANCE = 0.006


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Genera un informe técnico de validación para una carta Luna17."
    )
    parser.add_argument("image", type=Path, help="Imagen de carta que se va a revisar.")
    parser.add_argument("report", type=Path, help="Ruta del informe JSON de salida.")
    parser.add_argument("--card-id", required=True, help="Identificador estable, por ejemplo 19-el-sol.")
    parser.add_argument(
        "--character",
        choices=("none", "floky", "rubi", "avatar"),
        default="none",
        help="Personaje de referencia utilizado, si corresponde.",
    )
    parser.add_argument(
        "--watermark-state",
        choices=("none", "pending", "applied"),
        default="none",
        help="Estado declarado de la marca Luna17; no sustituye la inspección visual.",
    )
    return parser.parse_args()


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for chunk in iter(lambda: source.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    args = parse_args()
    image_path = args.image
    if not image_path.is_file():
        raise FileNotFoundError(f"No existe la imagen: {image_path}")
    if image_path.suffix.lower() not in ALLOWED_SUFFIXES:
        raise ValueError("La imagen debe ser PNG, WEBP o JPG.")

    with Image.open(image_path) as image:
        image.verify()
    with Image.open(image_path) as image:
        width, height = image.size
        mode = image.mode
        image_format = image.format

    ratio = width / height
    technical_checks = {
        "readable_image": True,
        "allowed_extension": True,
        "vertical_orientation": height > width,
        "ratio_2_to_3": abs(ratio - EXPECTED_RATIO) <= RATIO_TOLERANCE,
        "supported_color_mode": mode in {"RGB", "RGBA"},
    }
    technical_pass = all(technical_checks.values())

    report = {
        "schema_version": "1.0",
        "created_at": datetime.now(timezone.utc).isoformat(),
        "card_id": args.card_id,
        "source": str(image_path),
        "source_sha256": sha256(image_path),
        "image": {
            "format": image_format,
            "mode": mode,
            "width": width,
            "height": height,
            "ratio": round(ratio, 6),
            "bytes": image_path.stat().st_size,
        },
        "declared": {
            "character_reference": args.character,
            "watermark_state": args.watermark_state,
        },
        "technical_checks": technical_checks,
        "technical_result": "pass" if technical_pass else "fail",
        "manual_checks_required": [
            "El marco, paleta, grabado y jerarquía visual coinciden con Luna17.",
            "No hay texto, números, letras, logotipos, marcas ni artefactos generados.",
            "La escena es original y no reproduce una composición protegida.",
            "La figura, manos, objetos y proporciones no presentan defectos críticos.",
            "Si hay personaje, su identidad coincide con la referencia privada autorizada.",
            "Si la marca está aplicada, es legible, discreta y está abajo a la derecha en la versión derecha.",
            "La carta funciona a zoom, en tirada y en orientación invertida con indicador textual accesible.",
        ],
        "integrable": False,
        "integration_rule": "Solo cambiar a integrable tras registrar una revisión visual humana aprobada y las pruebas de la aplicación fuente.",
    }

    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"technical_result": report["technical_result"], "report": str(args.report)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
