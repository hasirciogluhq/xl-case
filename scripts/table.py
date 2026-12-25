#!/usr/bin/env python3
# Writes table.xl: the letters with a one-to-one upper and lower case form (the simple mappings of Unicode, as this Python's
# str.upper and str.lower know them), as ranges.

upper, lower = {}, {}
for cp in range(0x80, 0x110000):
    if 0xd800 <= cp <= 0xdfff:
        continue
    up, low = chr(cp).upper(), chr(cp).lower()
    if len(up) == 1 and up != chr(cp):
        upper[cp] = ord(up)
    if len(low) == 1 and low != chr(cp):
        lower[cp] = ord(low)
lower[0x130] = 0x69     # Python writes İ as i and a combining dot


def ranges(mapping):
    """[first, last, step, delta] of runs whose letters stand 1 or 2 apart and move by the same delta."""
    out = []
    for cp in sorted(mapping):
        delta = mapping[cp] - cp
        if out:
            first, last, step, d = out[-1]
            gap = cp - last
            if d == delta and (gap == step or (first == last and gap in (1, 2))):
                out[-1] = [first, cp, gap, d]
                continue
        out.append([cp, cp, 1, delta])
    return out


with open("src/table.xl", "w", newline="\n") as out:
    out.write("// The Unicode case mappings outside ASCII. Written by scripts/table.py.\n\n")
    out.write("/// The letters `first`, `first + step`, ... `last`, each `delta` away from its other form.\n")
    out.write("export struct CaseRange { first: u32, last: u32, step: u32, delta: i32 }\n")
    for name, what, mapping in (("TO_UPPER", "lower", upper), ("TO_LOWER", "upper", lower)):
        rows = [f"CaseRange {{ first: {a:#06x}, last: {b:#06x}, step: {s}, delta: {d} }}" for a, b, s, d in ranges(mapping)]
        out.write(f"\n/// The {what} case letters.\nexport const {name}: [CaseRange; {len(rows)}] = [\n")
        lines = [", ".join(rows[i:i + 2]) for i in range(0, len(rows), 2)]
        out.write("".join(f"    {line}{',' if i + 1 < len(lines) else ''}\n" for i, line in enumerate(lines)))
        out.write("]\n")
