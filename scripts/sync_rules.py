#!/usr/bin/env python3
"""Sync rules/surge/*.list to rules/clash/*.yaml (Clash / OpenClash / Stash classical format)."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SURGE_DIR = ROOT / "rules" / "surge"
CLASH_DIR = ROOT / "rules" / "clash"


def format_yaml_item(rule: str) -> str:
    needs_quote = (
        ": " in rule
        or " #" in rule
        or rule.startswith(("'", '"', "*", "&", "!", "%", "@", "`", "[", "{", "?", "-", ":"))
    )
    if needs_quote:
        escaped = rule.replace("'", "''")
        return f"  - '{escaped}'"
    return f"  - {rule}"


def convert_list_to_yaml(src: Path, dst: Path) -> int:
    rules: list[str] = []
    seen: set[str] = set()

    for raw in src.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith(";"):
            continue
        if line not in seen:
            seen.add(line)
            rules.append(line)

    dst.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        f"# AUTO-GENERATED FROM {src.relative_to(ROOT).as_posix()} — DO NOT EDIT MANUALLY",
        f"# TOTAL: {len(rules)}",
        "payload:",
        *(format_yaml_item(r) for r in rules),
        "",
    ]
    dst.write_text("\n".join(lines), encoding="utf-8")
    return len(rules)


def main() -> None:
    list_files = sorted(SURGE_DIR.glob("*.list"))
    if not list_files:
        print("No rules/surge/*.list files found.")
        return

    for src in list_files:
        dst = CLASH_DIR / f"{src.stem}.yaml"
        count = convert_list_to_yaml(src, dst)
        print(f"Synced {src.relative_to(ROOT)} -> {dst.relative_to(ROOT)} ({count} rules)")


if __name__ == "__main__":
    main()
