#!/usr/bin/env python3
"""Verify Antigravity theme plugins: WCAG contrast (alpha-composited), SVGs, and assets."""
import glob
import json
import os
import subprocess
import sys

MAX_IMAGE_BYTES = 4 * 1024 * 1024


def hex_to_rgba(h):
    h = h.lstrip("#")
    if len(h) == 6:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
    if len(h) == 8:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), int(h[6:8], 16) / 255.0)
    raise ValueError(f"Invalid hex color: {h}")


def composite(fg_hex, bg_hex):
    fr, fg, fb, fa = hex_to_rgba(fg_hex)
    br, bg, bb, _ = hex_to_rgba(bg_hex)
    return (
        int(round(fr * fa + br * (1.0 - fa))),
        int(round(fg * fa + bg * (1.0 - fa))),
        int(round(fb * fa + bb * (1.0 - fa))),
    )


def rel_lum(rgb):
    def ch(v):
        x = v / 255.0
        return x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4

    r, g, b = rgb[:3]
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(c1, c2):
    l1, l2 = rel_lum(c1), rel_lum(c2)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def check_svg_safe(svg_path):
    errors = []
    with open(svg_path, "r", encoding="utf-8") as f:
        text = f.read()
    for banned in ("<!DOCTYPE", "<script", "http://", "https://"):
        # Allow SVG XML namespace URI only
        if banned in ("http://", "https://"):
            cleaned = text.replace("http://www.w3.org/2000/svg", "")
            if banned in cleaned:
                errors.append(f"External URL marker '{banned}' found in {svg_path}")
        elif banned in text:
            errors.append(f"Forbidden token '{banned}' found in {svg_path}")
    res = subprocess.run(["xmllint", "--noout", svg_path], capture_output=True, text=True)
    if res.returncode != 0:
        errors.append(f"XML validation failed for {svg_path}: {res.stderr.strip()}")
    return errors


def verify_plugin(plugin_dir):
    errors = []
    plugin_json = os.path.join(plugin_dir, "plugin.json")
    print(f"\n=== Verifying {plugin_dir} ===")

    res = subprocess.run(["agy", "plugin", "validate", "--strict", plugin_dir], capture_output=True, text=True)
    if res.returncode != 0:
        errors.append(f"agy plugin validate failed:\n{res.stdout}\n{res.stderr}")
    else:
        print("  [OK] agy plugin validate --strict")

    with open(plugin_json, "r", encoding="utf-8") as f:
        manifest = json.load(f)
    logo_rel = manifest.get("logo")
    if logo_rel:
        logo_path = os.path.join(plugin_dir, logo_rel)
        if not os.path.exists(logo_path):
            errors.append(f"Missing logo: {logo_path}")

    for svg_path in sorted(glob.glob(os.path.join(plugin_dir, "assets", "*.svg"))):
        svg_errs = check_svg_safe(svg_path)
        if svg_errs:
            errors.extend(svg_errs)
        else:
            print(f"  [OK] SVG safe & well-formed: {os.path.relpath(svg_path, plugin_dir)} ({os.path.getsize(svg_path)} B)")

    for theme_path in sorted(glob.glob(os.path.join(plugin_dir, "themes", "*.json"))):
        with open(theme_path, "r", encoding="utf-8") as f:
            data = json.load(f)
        tid = data.get("id", os.path.basename(theme_path))
        s = data["seeds"]
        syn = data["syntax"]
        bg = hex_to_rgba(s["background"])
        card = composite(s["card"], s["background"])
        sidebar = hex_to_rgba(s["sidebar"])

        checks = [
            ("foreground / background", hex_to_rgba(s["foreground"]), bg, 4.5),
            ("foreground / card", hex_to_rgba(s["foreground"]), card, 4.5),
            ("foreground / sidebar", hex_to_rgba(s["foreground"]), sidebar, 4.5),
            ("primaryForeground / primary", hex_to_rgba(s["primaryForeground"]), hex_to_rgba(s["primary"]), 4.5),
            ("codeForeground / card", hex_to_rgba(s["codeForeground"]), card, 3.0),
            ("link / card", hex_to_rgba(s["link"]), card, 3.0),
            ("success / card", hex_to_rgba(s["success"]), card, 3.0),
            ("warning / card", hex_to_rgba(s["warning"]), card, 3.0),
            ("error / card", hex_to_rgba(s["error"]), card, 3.0),
            ("syntax.comment / card", hex_to_rgba(syn["comment"]), card, 3.0),
        ]
        print(f"\n  Theme: {tid} (card composited #{card[0]:02x}{card[1]:02x}{card[2]:02x})")
        for label, c1, c2, floor in checks:
            r = ratio(c1, c2)
            ok = r >= floor
            tag = "OK" if ok else "FAIL"
            print(f"    [{tag}] {label:28s}: {r:5.2f}:1 (min {floor}:1)")
            if not ok:
                errors.append(f"{tid}: {label} ratio {r:.2f} < {floor}")

        for tok, val in syn.items():
            r = ratio(hex_to_rgba(val), card)
            if r < 3.0:
                errors.append(f"{tid}: syntax.{tok} ({val}) ratio {r:.2f} < 3.0")

        for slot, cfg in data.get("wallpapers", {}).items():
            wp = os.path.join(plugin_dir, cfg["src"])
            if not os.path.exists(wp):
                errors.append(f"{tid}: missing wallpaper {slot} -> {wp}")
            else:
                sz = os.path.getsize(wp)
                if sz > MAX_IMAGE_BYTES:
                    errors.append(f"{tid}: wallpaper {slot} exceeds 4 MiB ({sz} B)")
                else:
                    print(f"    [OK] wallpaper.{slot:10s}: {cfg['src']} ({sz/1024:.1f} KiB, opacity={cfg.get('opacity')})")

    return errors


def main():
    targets = sys.argv[1:] or sorted(
        d for d in glob.glob(os.path.join("antigravity", "*"))
        if os.path.isfile(os.path.join(d, "plugin.json"))
    )
    all_errors = []
    for target in targets:
        all_errors.extend(verify_plugin(target))
    if all_errors:
        print("\nVerification FAILED:")
        for e in all_errors:
            print("  -", e)
        sys.exit(1)
    print("\nAll checks passed.")


if __name__ == "__main__":
    main()
