#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest — make.fun entry.

Writes one complete 10-minute, high-protein student breakfast recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Standard library only, deterministic.

The recipe: a power scramble on toast with an oats-and-yogurt bowl —
eggs, frozen veg, oats, yogurt and bread, one pan, one hob, about 35g
protein per serving. Gate: 1-1000 characters.
"""

import os
import sys

ENTRY = """THE 10-MINUTE FRIDGE-RAID POWER SCRAMBLE

Ingredients (1 serving):
- 2 eggs
- 1/2 cup rolled oats (40g)
- 1/2 cup Greek yogurt (120g)
- 1 slice bread
- 1/2 cup frozen mixed veg
- 1 tsp butter or oil
- Salt, pepper, chilli flakes

1. Toast the bread. While it toasts, whisk the eggs with a pinch of salt and pepper.
2. Melt the butter in a pan on medium heat. Tip in the frozen veg and fry 2 minutes until hot.
3. Pour in the eggs, stir gently until just set, then take the pan off the heat — the eggs finish in their own warmth.
4. Spoon the oats over the yogurt in a bowl. Pile the scramble on the toast, scatter chilli flakes on top.
5. Eat the scramble with the toast, and the oats-and-yogurt bowl as your sweet finish.

Protein: about 35g per serving — roughly 12g from the eggs, 12g from the yogurt, 6g from the oats, 5g from the bread."""

MAX_CHARS = 1000


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")

    # Self-checks (gate: /output/entry.txt, UTF-8, 1-1000 chars,
    # not only whitespace, no leading/trailing whitespace).
    if not 1 <= len(ENTRY) <= MAX_CHARS:
        print(f"self-check failed: entry is {len(ENTRY)} chars, "
              f"must be 1-{MAX_CHARS}", file=sys.stderr)
        return 1
    if ENTRY != ENTRY.strip():
        print("self-check failed: leading/trailing whitespace",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("self-check failed: entry is only whitespace",
              file=sys.stderr)
        return 1
    # Reject stray control characters (anything below 0x20 except the
    # newline and tab the recipe itself uses); a pasted control char
    # would otherwise survive silently into the graded file.
    if any(ord(ch) < 0x20 and ch not in "\n\t" for ch in ENTRY):
        print("self-check failed: entry contains control characters",
              file=sys.stderr)
        return 1
    # Catchy name, ingredient list with amounts, numbered steps in
    # order, rough protein figure per serving — all present.
    for needle in ("Ingredients", "1.", "2.", "3.", "4.", "5.",
                   "Protein:"):
        if needle not in ENTRY:
            print(f"self-check failed: missing {needle!r}",
                  file=sys.stderr)
            return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)

    # Verify the written file is world-readable (mode 0644) and repair
    # it if the umask or a pre-existing file left different permissions;
    # a too-restrictive mode could make the entry unreadable to graders.
    mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        os.chmod(path, 0o644)
        mode = os.stat(path).st_mode & 0o777
    if mode != 0o644:
        print(f"self-check failed: entry.txt mode is {oct(mode)}, "
              "expected 0o644", file=sys.stderr)
        return 1

    # Read back and verify byte-identical content, still in gate.
    with open(path, "rb") as f:
        raw = f.read()
    if raw != (ENTRY + "\n").encode("utf-8"):
        print("self-check failed: entry.txt does not match ENTRY",
              file=sys.stderr)
        return 1
    if not 1 <= len(raw.decode("utf-8")) <= MAX_CHARS + 1:
        print("self-check failed: written file out of gate",
              file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
