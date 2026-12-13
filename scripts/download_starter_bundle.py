#!/usr/bin/env python3
"""House of Fire Studio — All-In-One Starter Model Bundle Downloader.

Pre-downloads the curated starter weights into app/ckpts so Video, Image,
Local Director LLM, Voice (Speech/TTS), and Music generation are ready
immediately — without waiting for first-click downloads inside the UI.

All downloads come directly from the official public Hugging Face repositories
configured in app/defaults/*.json (INT8 quantized checkpoints by default for
best quality-to-VRAM balance across 12-24+ GB NVIDIA GPUs).

Usage:
    python scripts/download_starter_bundle.py                # Full bundle (Video+Image+LLM+Voice+Music)
    python scripts/download_starter_bundle.py --tier audio   # Voice + Music only
    python scripts/download_starter_bundle.py --tier core    # Video + Image + Director LLM
    python scripts/download_starter_bundle.py --dry-run      # Show planned files & exit
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.request
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
APP_DIR = ROOT_DIR / "app"
DEFAULTS_DIR = APP_DIR / "defaults"
CKPTS_DIR = APP_DIR / "ckpts"

# Starter model groups mapped directly to app/defaults/<model>.json
MODEL_GROUPS = {
    "video": [
        "ltx2_22B_distilled_1_1",
    ],
    "image": [
        "flux2_klein_9b",
    ],
    "voice": [
        "kugelaudio_0_open",
        "qwen3_tts_customvoice",
    ],
    "music": [
        "ace_step_v1_5_xl_sft_lm_4b",
    ],
}

# Local Director LLM (GGUF) — matches _DEFAULT_LLM_REPO in app/launch.py
DIRECTOR_LLM_REPO = "Abhiray/gemma-4-E4B-it-heretic-GGUF"


def _pick_preferred_url(urls: list[str], quant: str = "int8") -> list[str]:
    """Select INT8 checkpoint when both BF16 and INT8 variants are listed."""
    if not urls:
        return []
    if quant == "int8":
        int8_urls = [u for u in urls if "int8" in u.lower()]
        if int8_urls:
            return int8_urls
    return [urls[0]]


def _resolve_urls(model_name: str, seen: set[str] | None = None) -> list[tuple[str, str]]:
    """Return list of (url, target_subdir) for a model definition."""
    if seen is None:
        seen = set()
    if model_name in seen:
        return []
    seen.add(model_name)

    def_path = DEFAULTS_DIR / f"{model_name}.json"
    if not def_path.is_file():
        print(f"  [WARN] Definition not found: {def_path}")
        return []

    data = json.loads(def_path.read_text(encoding="utf-8"))
    model = data.get("model", {})
    results: list[tuple[str, str]] = []

    raw_urls = model.get("URLs")
    if isinstance(raw_urls, str):
        # Indirect reference to another defaults/<name>.json
        results.extend(_resolve_urls(raw_urls, seen))
    elif isinstance(raw_urls, list):
        for u in _pick_preferred_url(raw_urls):
            results.append((u, ""))

    raw_te = model.get("text_encoder_URLs")
    te_folder = model.get("text_encoder_folder", "")
    if isinstance(raw_te, list):
        for u in _pick_preferred_url(raw_te):
            results.append((u, te_folder))

    return results


def _download_file(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    if dest.is_file() and dest.stat().st_size > 1024:
        print(f"  [SKIP] Already exists: {dest.relative_to(ROOT_DIR)}")
        return

    print(f"  [GET]  {url}")
    print(f"         -> {dest.relative_to(ROOT_DIR)}")

    # Prefer huggingface_hub if installed (supports resume + fast transfer)
    if "huggingface.co/" in url and "/resolve/" in url:
        try:
            from huggingface_hub import hf_hub_download

            parts = url.split("huggingface.co/", 1)[1]
            repo_id, rest = parts.split("/resolve/", 1)
            revision, filename = rest.split("/", 1)
            local_tmp = hf_hub_download(
                repo_id=repo_id,
                filename=filename,
                revision=revision,
                local_dir=str(dest.parent),
            )
            downloaded = Path(local_tmp)
            if downloaded.resolve() != dest.resolve() and downloaded.is_file():
                os.replace(downloaded, dest)
            print(f"  [OK]   {dest.name}")
            return
        except Exception as exc:
            print(f"  [INFO] hf_hub_download fallback ({exc}); streaming via urllib...")

    tmp_path = dest.with_suffix(dest.suffix + ".part")
    req = urllib.request.Request(url, headers={"User-Agent": "HouseOfFireStudio/1.0"})
    with urllib.request.urlopen(req, timeout=60) as resp, open(tmp_path, "wb") as out:
        total = int(resp.headers.get("Content-Length") or 0)
        done = 0
        while True:
            chunk = resp.read(1024 * 1024)
            if not chunk:
                break
            out.write(chunk)
            done += len(chunk)
            if total > 0:
                pct = (done / total) * 100
                print(f"\r         {done / (1024**2):.1f} / {total / (1024**2):.1f} MiB ({pct:.1f}%)", end="", flush=True)
        print()
    os.replace(tmp_path, dest)
    print(f"  [OK]   {dest.name}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Download House of Fire Studio starter model bundle.")
    parser.add_argument(
        "--tier",
        choices=("all", "core", "audio"),
        default="all",
        help="all = Video+Image+Voice+Music (default); core = Video+Image; audio = Voice+Music",
    )
    parser.add_argument("--dry-run", action="store_true", help="List files without downloading.")
    args = parser.parse_args()

    selected_groups = (
        ("video", "image", "voice", "music")
        if args.tier == "all"
        else ("video", "image")
        if args.tier == "core"
        else ("voice", "music")
    )

    print("=" * 64)
    print("  HOUSE OF FIRE STUDIO — Starter Model Bundle Downloader")
    print(f"  Tier: {args.tier} ({', '.join(selected_groups)})")
    print(f"  Destination: {CKPTS_DIR}")
    print("=" * 64)

    plan: list[tuple[str, str, Path]] = []
    for group in selected_groups:
        for model_name in MODEL_GROUPS[group]:
            for url, subdir in _resolve_urls(model_name):
                filename = url.rsplit("/", 1)[-1]
                target = CKPTS_DIR / subdir / filename if subdir else CKPTS_DIR / filename
                plan.append((group, url, target))

    for group, url, target in plan:
        status = "EXISTS" if target.is_file() else "DOWNLOAD"
        print(f"  [{group.upper():5s}] [{status:8s}] {target.relative_to(ROOT_DIR)}")
        if args.dry_run:
            print(f"                    {url}")

    print()
    print(f"  [NOTE] Shared VAE/encoders, SeedVC audio assets, and Local Director LLM")
    print(f"         ({DIRECTOR_LLM_REPO}) download automatically on first generation.")

    if args.dry_run:
        print("\nDry run complete — no files were downloaded.")
        return 0

    CKPTS_DIR.mkdir(parents=True, exist_ok=True)
    for group, url, target in plan:
        print(f"\n>>> [{group.upper()}] {target.name}")
        _download_file(url, target)

    print("\nAll selected starter checkpoints are ready in app/ckpts!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
