#!/usr/bin/env python3
"""Extract user and assistant messages from Antigravity, Claude Code, and Codex JSONL logs.

Usage:
  extract-conversations.py <output-dir> [--antigravity-dir DIR] [--claude-dir DIR] [--codex-dir DIR] [options]

Options:
  --antigravity-dir DIR  Antigravity brain root containing transcript*.jsonl (repeatable, recursive)
  --claude-dir DIR       Claude project conversation directory (repeatable)
  --codex-dir DIR        Codex sessions root directory (repeatable, recursive)
  --cwd PATH             Only include conversations where detected cwd matches this path
  --batches N            Number of batch manifests to create (default: 5)
  --from YYYY-MM-DD      Include conversations modified on or after this date
  --to YYYY-MM-DD        Include conversations modified on or before this date
  --min-size BYTES       Minimum file size in bytes (default: 500)
"""

import argparse
import glob
import json
import os
import sys
from datetime import date, datetime
from typing import Any


def file_mod_date(fpath: str) -> date:
    return datetime.fromtimestamp(os.path.getmtime(fpath)).date()


def extract_texts(content: Any) -> list[str]:
    texts: list[str] = []
    if isinstance(content, str):
        texts.append(content)
        return texts
    if isinstance(content, dict):
        for key in ("text", "content"):
            if isinstance(content.get(key), str):
                texts.append(content[key])
        if isinstance(content.get("parts"), list):
            texts.extend(extract_texts(content["parts"]))
        return texts
    if isinstance(content, list):
        for item in content:
            if isinstance(item, str):
                texts.append(item)
            elif isinstance(item, dict):
                item_type = item.get("type", "")
                if item_type in {"text", "input_text", "output_text"} and isinstance(item.get("text"), str):
                    texts.append(item["text"])
                elif isinstance(item.get("text"), str) and not item_type:
                    texts.append(item["text"])
    return texts


def append_message(messages: list[str], role: str, text: str, max_len: int) -> None:
    clean = text.strip()
    if not clean or len(clean) <= 10:
        return
    if clean.startswith("<system-reminder>") and clean.endswith("</system-reminder>"):
        return
    norm = role.lower()
    if norm in {"user", "human"}:
        messages.append(f"[USER]: {text[:max_len]}")
    elif norm in {"assistant", "model", "agent"}:
        messages.append(f"[ASSISTANT]: {text[:max_len]}")


def extract_messages(fpath: str, hinted_provider: str = "unknown") -> tuple[str, str, list[str]]:
    provider = hinted_provider
    cwd = ""
    messages: list[str] = []

    with open(fpath, encoding="utf-8", errors="replace") as handle:
        for line in handle:
            try:
                entry = json.loads(line)
            except (json.JSONDecodeError, ValueError):
                continue
            if not isinstance(entry, dict):
                continue

            entry_type = str(entry.get("type", ""))

            if isinstance(entry.get("cwd"), str) and not cwd:
                cwd = entry["cwd"]
                if provider == "unknown":
                    provider = "claude"

            if entry_type == "session_meta":
                payload = entry.get("payload")
                if isinstance(payload, dict):
                    provider = "codex"
                    if isinstance(payload.get("cwd"), str) and not cwd:
                        cwd = payload["cwd"]
                continue

            if hinted_provider == "antigravity" or os.path.basename(fpath) in {"transcript.jsonl", "transcript_full.jsonl"}:
                provider = "antigravity"
                role = str(entry.get("role") or entry.get("author") or entry.get("sender") or entry_type)
                if role.lower() in {"user", "human", "assistant", "model", "agent"}:
                    raw = entry.get("content")
                    if raw is None:
                        raw = entry.get("text")
                    if raw is None and isinstance(entry.get("message"), dict):
                        raw = entry["message"].get("content", entry["message"].get("text"))
                    if raw is None and isinstance(entry.get("parts"), list):
                        raw = entry["parts"]
                    if raw is not None:
                        max_len = 3000 if role.lower() in {"user", "human"} else 800
                        for text in extract_texts(raw):
                            append_message(messages, role, text, max_len)
                continue

            if entry_type in {"user", "assistant"}:
                provider = "claude"
                if entry_type == "user" and entry.get("isMeta"):
                    continue
                msg = entry.get("message")
                if not isinstance(msg, dict):
                    continue
                for text in extract_texts(msg.get("content", "")):
                    append_message(messages, entry_type, text, 3000 if entry_type == "user" else 800)
                continue

            if entry_type != "response_item":
                continue

            payload = entry.get("payload")
            if not isinstance(payload, dict) or payload.get("type") != "message":
                continue
            role = str(payload.get("role", ""))
            if role not in {"user", "assistant"}:
                continue
            provider = "codex"
            for text in extract_texts(payload.get("content", "")):
                append_message(messages, role, text, 3000 if role == "user" else 800)

    return provider, cwd, messages


def discover_files(
    antigravity_dirs: list[str],
    claude_dirs: list[str],
    codex_dirs: list[str],
) -> list[tuple[str, str]]:
    files: list[tuple[str, str]] = []
    seen: set[str] = set()

    for root in antigravity_dirs:
        transcripts: list[str] = []
        fallback_jsonl: list[str] = []
        for dirpath, _dirnames, filenames in os.walk(root):
            for fname in filenames:
                fpath = os.path.join(dirpath, fname)
                if fname == "transcript.jsonl":
                    transcripts.append(fpath)
                elif fname.endswith(".jsonl"):
                    fallback_jsonl.append(fpath)
        candidates = transcripts if transcripts else fallback_jsonl
        for fpath in candidates:
            real = os.path.realpath(fpath)
            if real not in seen:
                seen.add(real)
                files.append(("antigravity", real))

    for root in claude_dirs:
        for fpath in glob.glob(os.path.join(root, "*.jsonl")):
            real = os.path.realpath(fpath)
            if real not in seen:
                seen.add(real)
                files.append(("claude", real))

    for root in codex_dirs:
        for fpath in glob.glob(os.path.join(root, "**", "*.jsonl"), recursive=True):
            real = os.path.realpath(fpath)
            if real not in seen:
                seen.add(real)
                files.append(("codex", real))

    return files


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Extract messages from Antigravity, Claude Code, and Codex conversation JSONL files."
    )
    parser.add_argument("output_dir", help="Directory to write extracted conversations")
    parser.add_argument(
        "--antigravity-dir",
        action="append",
        default=[],
        help="Antigravity brain root directory containing transcript.jsonl files (repeatable, recursive)",
    )
    parser.add_argument("--claude-dir", action="append", default=[], help="Claude project dir containing .jsonl files")
    parser.add_argument("--codex-dir", action="append", default=[], help="Codex sessions root (searched recursively)")
    parser.add_argument("--cwd", help="Only include conversations where detected cwd matches this path")
    parser.add_argument("--batches", type=int, default=5, help="Number of batch manifests (default: 5)")
    parser.add_argument("--from", dest="from_date", type=date.fromisoformat, help="Modified on or after YYYY-MM-DD")
    parser.add_argument("--to", dest="to_date", type=date.fromisoformat, help="Modified on or before YYYY-MM-DD")
    parser.add_argument("--min-size", type=int, default=500, help="Minimum file size in bytes (default: 500)")
    args = parser.parse_args()

    if not args.antigravity_dir and not args.claude_dir and not args.codex_dir:
        parser.error("at least one input source is required (--antigravity-dir, --claude-dir, or --codex-dir)")

    os.makedirs(args.output_dir, exist_ok=True)

    discovered = []
    for hinted, fpath in discover_files(args.antigravity_dir, args.claude_dir, args.codex_dir):
        if os.path.getsize(fpath) < args.min_size:
            continue
        if args.from_date or args.to_date:
            mod = file_mod_date(fpath)
            if args.from_date and mod < args.from_date:
                continue
            if args.to_date and mod > args.to_date:
                continue
        discovered.append((hinted, fpath))

    discovered.sort(key=lambda item: os.path.getmtime(item[1]), reverse=True)
    print(f"Found {len(discovered)} candidate conversations", file=sys.stderr)

    extracted: list[str] = []
    provider_counts: dict[str, int] = {"antigravity": 0, "claude": 0, "codex": 0, "unknown": 0}

    for idx, (hinted, fpath) in enumerate(discovered):
        provider, cwd, messages = extract_messages(fpath, hinted_provider=hinted)
        if args.cwd and cwd and os.path.realpath(cwd) != os.path.realpath(args.cwd):
            continue
        if not messages:
            continue

        provider_counts[provider] = provider_counts.get(provider, 0) + 1
        fname = os.path.basename(fpath).replace(".jsonl", "")
        out_path = os.path.join(args.output_dir, f"{idx:03d}_{provider}_{fname}.txt")
        with open(out_path, "w", encoding="utf-8") as out:
            out.write(f"[PROVIDER]: {provider}\n")
            if cwd:
                out.write(f"[CWD]: {cwd}\n")
            out.write(f"[SOURCE_FILE]: {fpath}\n\n")
            out.write("\n\n".join(messages))
            out.write("\n")
        extracted.append(out_path)

    print(
        f"Extracted {len(extracted)} conversations with content "
        f"(antigravity={provider_counts.get('antigravity', 0)}, "
        f"claude={provider_counts.get('claude', 0)}, "
        f"codex={provider_counts.get('codex', 0)}, "
        f"unknown={provider_counts.get('unknown', 0)})",
        file=sys.stderr,
    )

    batch_dir = os.path.join(args.output_dir, "batches")
    os.makedirs(batch_dir, exist_ok=True)
    batch_size = max(1, (len(extracted) + max(1, args.batches) - 1) // max(1, args.batches))

    for b in range(max(1, args.batches)):
        batch_files = extracted[b * batch_size : (b + 1) * batch_size]
        if not batch_files:
            continue
        manifest = os.path.join(batch_dir, f"batch_{b}.txt")
        with open(manifest, "w", encoding="utf-8") as mf:
            mf.write("\n".join(batch_files) + "\n")
        print(f"Batch {b}: {len(batch_files)} conversations", file=sys.stderr)

    print(args.output_dir)


if __name__ == "__main__":
    main()
