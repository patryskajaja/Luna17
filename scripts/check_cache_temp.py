#!/usr/bin/env python3
"""Inventario no destructivo de caché y temporales de un proyecto."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

CACHE_DIRS = {
    ".cache",
    ".expo",
    ".metro-cache",
    ".turbo",
    ".vite",
    "tmp",
    "temp",
}
CACHE_PATHS = {
    "node_modules/.cache",
    "android/.gradle",
    "android/app/build",
    "ios/build",
}
TEMP_SUFFIXES = {".tmp", ".temp", ".cache", ".bak", ".swp"}
TEMP_NAMES = {".ds_store", "thumbs.db"}
SKIP_DIRS = {".git", "node_modules"}


def readable_size(size: int) -> str:
    units = ("B", "KB", "MB", "GB", "TB")
    value = float(size)
    for unit in units:
        if value < 1024 or unit == units[-1]:
            return f"{value:.1f} {unit}"
        value /= 1024
    return f"{size} B"


def tree_size(path: Path, max_files: int) -> tuple[int, int, bool]:
    total = 0
    files = 0
    truncated = False
    if path.is_file():
        try:
            return path.stat().st_size, 1, False
        except OSError:
            return 0, 0, False
    for child in path.rglob("*"):
        if files >= max_files:
            truncated = True
            break
        if child.is_symlink() or not child.is_file():
            continue
        try:
            total += child.stat().st_size
            files += 1
        except OSError:
            continue
    return total, files, truncated


def add_entry(entries: list[dict], root: Path, path: Path, kind: str, max_files: int) -> None:
    size, files, truncated = tree_size(path, max_files)
    entries.append(
        {
            "path": str(path.relative_to(root)),
            "kind": kind,
            "bytes": size,
            "files": files,
            "truncated": truncated,
        }
    )


def scan(root: Path, max_files: int) -> list[dict]:
    entries: list[dict] = []
    seen: set[Path] = set()

    for relative in sorted(CACHE_PATHS):
        path = root / relative
        if path.exists() and not path.is_symlink():
            seen.add(path.resolve())
            add_entry(entries, root, path, "cache", max_files)

    for path in root.rglob("*"):
        if path.is_symlink():
            continue
        relative_parts = path.relative_to(root).parts
        if any(part in SKIP_DIRS for part in relative_parts[:-1]):
            continue
        if path.is_dir() and path.name.lower() in CACHE_DIRS:
            resolved = path.resolve()
            if resolved not in seen:
                seen.add(resolved)
                add_entry(entries, root, path, "cache", max_files)
        elif path.is_file() and (path.suffix.lower() in TEMP_SUFFIXES or path.name.lower() in TEMP_NAMES):
            add_entry(entries, root, path, "temporary", max_files)

    return sorted(entries, key=lambda entry: (entry["kind"], entry["path"]))


def main() -> None:
    parser = argparse.ArgumentParser(description="Inventaría caché y temporales sin borrar nada.")
    parser.add_argument("root", type=Path, help="Carpeta del proyecto que se revisará.")
    parser.add_argument("--max-files", type=int, default=5000, help="Máximo de archivos contados por entrada.")
    parser.add_argument("--json", action="store_true", help="Emite JSON para automatización.")
    args = parser.parse_args()

    root = args.root.expanduser().resolve()
    if not root.is_dir():
        parser.error(f"La carpeta no existe: {root}")
    if args.max_files < 1:
        parser.error("--max-files debe ser mayor que cero")

    entries = scan(root, args.max_files)
    total = sum(entry["bytes"] for entry in entries)
    report = {
        "root": str(root),
        "entries": entries,
        "entry_count": len(entries),
        "total_bytes": total,
        "total_human": readable_size(total),
        "destructive_action": False,
    }

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return

    print(f"Carpeta: {root}")
    print("Modo: solo lectura; no se ha eliminado ni modificado nada.")
    print(f"Entradas detectadas: {report['entry_count']} · Tamaño: {report['total_human']}")
    for entry in entries:
        suffix = " (conteo parcial)" if entry["truncated"] else ""
        print(f"- [{entry['kind']}] {entry['path']} · {entry['files']} archivo(s) · {readable_size(entry['bytes'])}{suffix}")


if __name__ == "__main__":
    main()
