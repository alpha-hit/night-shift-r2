#!/usr/bin/env python3
"""Night Shift Operator: retro-futuristic mission patch (round-2 polish).

Brief: one original illustration card for an autonomous night-shift AI
operator, as a retro-futuristic mission patch. Bold silhouettes, high
contrast, readable at sleeve-patch / thumbnail size, crisp lettering,
mid-century screen-print and space-agency emblem flavour.

Three original candidates drafted for this round:
  1. An owl perched on an orbit ring, motto "WIDE AWAKE AT 03:00".
     Rejected: owls and 03:00-on-an-orbit are the most crowded ideas in
     this field; it would read as one more of the same at thumbnail size.
  2. A lighthouse whose beam is a radio waveform, motto "THE LIGHT
     KEEPS WATCH". Rejected: handsome but generic, and it says nothing
     about the operator, the headset, or the shift itself.
  3. CHOSEN: the operator's wall clock is the moon. Its hands sit at
     03:47, it wears the operator's headset with a mic boom, and below
     it the third coffee of the night steams inside its own orbit ring.
     Motto on a ribbon: "WE KEEP THE DARK ON SCHEDULE" -- the twist is
     that the dark is not endured, it is timetabled. Specifics carry it:
     03:47 on the hands, THIRD COFFEE and CHANNEL 07 on the rim.

Pure standard library only (the grader image has no Pillow). Writes a
deterministic SVG card plus a one-line entry.txt into
$MAKEFUN_OUTPUT_DIR (falling back to /output, then the cwd).
"""

import math
import os

# --- palette: mid-century screen print, four inks on deep navy -----------
NAVY = "#0E2440"
NAVY_DEEP = "#081831"
CREAM = "#F6E7C8"
ORANGE = "#E86A2C"
TEAL = "#2A9D8F"
GOLD = "#F2B33D"
INK = "#10243E"

CX = 600          # patch centre x
CY = 600          # patch centre y
CLOCK_CY = 505    # clock-moon centre y
CLOCK_R = 232


def polar(cx, cy, r, deg):
    """Point at angle deg (0 = up, clockwise) from (cx, cy)."""
    a = math.radians(deg)
    return cx + r * math.sin(a), cy - r * math.cos(a)


def f(v):
    return f"{v:.1f}"


def stars():
    """Deterministic starfield inside the patch, clear of the emblem."""
    pts = [
        (250, 330, 5), (330, 250, 4), (905, 300, 5), (845, 215, 4),
        (215, 520, 4), (985, 540, 4), (300, 760, 4), (915, 745, 5),
        (420, 185, 4), (760, 175, 4), (180, 660, 3), (1025, 665, 3),
        (255, 875, 3), (950, 870, 3), (505, 150, 3), (690, 145, 3),
    ]
    out = []
    for x, y, r in pts:
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{CREAM}"/>')
    # four-point sparkles, screen-print style
    for x, y, s in [(355, 395, 26), (868, 430, 22), (300, 640, 18), (905, 625, 18)]:
        out.append(
            f'<path d="M {x} {y - s} L {x + s * 0.22:.0f} {y - s * 0.22:.0f} '
            f'L {x + s} {y} L {x + s * 0.22:.0f} {y + s * 0.22:.0f} '
            f'L {x} {y + s} L {x - s * 0.22:.0f} {y + s * 0.22:.0f} '
            f'L {x - s} {y} L {x - s * 0.22:.0f} {y - s * 0.22:.0f} Z" fill="{GOLD}"/>'
        )
    return "\n".join(out)


def clock():
    """The moon-faced wall clock, hands at 03:47."""
    out = []
    # craters first (clipped by the face circle drawn over the rim later)
    out.append(f'<circle cx="{CX}" cy="{CLOCK_CY}" r="{CLOCK_R}" fill="{CREAM}"/>')
    for x, y, r in [(505, 420, 34), (700, 600, 26), (545, 640, 20), (715, 405, 17)]:
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#EAD3A6"/>')
    # tick marks: 12 bold, quarters bolder
    for i in range(12):
        deg = i * 30
        long = i % 3 == 0
        x1, y1 = polar(CX, CLOCK_CY, CLOCK_R - (34 if long else 24), deg)
        x2, y2 = polar(CX, CLOCK_CY, CLOCK_R - 10, deg)
        out.append(
            f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" '
            f'stroke="{INK}" stroke-width="{11 if long else 7}" stroke-linecap="round"/>'
        )
    # numerals at the quarters
    for label, deg in [("12", 0), ("3", 90), ("9", 270)]:
        x, y = polar(CX, CLOCK_CY, CLOCK_R - 72, deg)
        out.append(
            f'<text x="{f(x)}" y="{f(y + 24)}" text-anchor="middle" '
            f'font-size="64" font-weight="900" fill="{INK}">{label}</text>'
        )
    # hands at 03:47 -- hour hand just shy of 4, minute hand on 47
    hour_deg = (3 + 47 / 60) / 12 * 360
    minute_deg = 47 / 60 * 360
    hx, hy = polar(CX, CLOCK_CY, 118, hour_deg)
    mx, my = polar(CX, CLOCK_CY, 172, minute_deg)
    out.append(
        f'<line x1="{CX}" y1="{CLOCK_CY}" x2="{f(hx)}" y2="{f(hy)}" '
        f'stroke="{INK}" stroke-width="26" stroke-linecap="round"/>'
    )
    out.append(
        f'<line x1="{CX}" y1="{CLOCK_CY}" x2="{f(mx)}" y2="{f(my)}" '
        f'stroke="{ORANGE}" stroke-width="17" stroke-linecap="round"/>'
    )
    out.append(f'<circle cx="{CX}" cy="{CLOCK_CY}" r="24" fill="{ORANGE}"/>')
    out.append(f'<circle cx="{CX}" cy="{CLOCK_CY}" r="10" fill="{CREAM}"/>')
    # rim
    out.append(
        f'<circle cx="{CX}" cy="{CLOCK_CY}" r="{CLOCK_R}" fill="none" '
        f'stroke="{TEAL}" stroke-width="20"/>'
    )
    return "\n".join(out)


def headset():
    """Operator headset over the clock: band, ear cups, mic boom."""
    out = []
    r = CLOCK_R + 34
    x1, y1 = polar(CX, CLOCK_CY, r, -102)
    x2, y2 = polar(CX, CLOCK_CY, r, 102)
    out.append(
        f'<path d="M {f(x1)} {f(y1)} A {r} {r} 0 1 1 {f(x2)} {f(y2)}" fill="none" '
        f'stroke="{ORANGE}" stroke-width="34" stroke-linecap="round"/>'
    )
    # ear cups
    for side in (-1, 1):
        x = CX + side * (CLOCK_R + 30)
        out.append(
            f'<rect x="{x - 42}" y="{CLOCK_CY - 78}" width="84" height="156" rx="40" '
            f'fill="{ORANGE}"/>'
        )
        out.append(
            f'<rect x="{x - 20}" y="{CLOCK_CY - 52}" width="40" height="104" rx="20" '
            f'fill="{NAVY}"/>'
        )
    return "\n".join(out)


def mic():
    """Mic boom, drawn last so it crosses in front of clock and mug."""
    out = []
    out.append(
        f'<path d="M {CX + CLOCK_R + 62} {CLOCK_CY + 66} '
        f'C {CX + 316} {CLOCK_CY + 228}, {CX + 212} {CLOCK_CY + 286}, '
        f'{CX + 118} {CLOCK_CY + 276}" fill="none" stroke="{CREAM}" '
        f'stroke-width="17" stroke-linecap="round"/>'
    )
    out.append(f'<circle cx="{CX + 102}" cy="{CLOCK_CY + 274}" r="28" fill="{GOLD}"/>')
    out.append(f'<circle cx="{CX + 102}" cy="{CLOCK_CY + 274}" r="13" fill="{INK}"/>')
    # little transmission arcs off the mic, opening toward the clock
    for rr in (48, 76):
        out.append(
            f'<path d="M {CX + 102 - rr * 0.72:.0f} {CLOCK_CY + 274 - rr * 0.72:.0f} '
            f'A {rr} {rr} 0 0 0 {CX + 102 - rr * 0.72:.0f} {CLOCK_CY + 274 + rr * 0.72:.0f}" '
            f'fill="none" stroke="{ORANGE}" stroke-width="11" stroke-linecap="round"/>'
        )
    return "\n".join(out)


def coffee():
    """The third coffee, steaming inside its own orbit ring."""
    out = []
    top, bottom, half = 712, 852, 104
    # orbit ring behind/around the mug, tilted
    out.append(
        f'<ellipse cx="{CX}" cy="790" rx="196" ry="52" fill="none" '
        f'stroke="{GOLD}" stroke-width="10" transform="rotate(-14 {CX} 790)"/>'
    )
    # mug body
    out.append(
        f'<path d="M {CX - half} {top} L {CX + half} {top} L {CX + half - 18} {bottom} '
        f'Q {CX + half - 22} {bottom + 16} {CX + half - 44} {bottom + 16} '
        f'L {CX - half + 44} {bottom + 16} Q {CX - half + 22} {bottom + 16} '
        f'{CX - half + 18} {bottom} Z" fill="{TEAL}"/>'
    )
    # handle
    out.append(
        f'<path d="M {CX + half - 6} {top + 34} C {CX + half + 74} {top + 40}, '
        f'{CX + half + 74} {top + 108}, {CX + half - 14} {top + 116}" fill="none" '
        f'stroke="{TEAL}" stroke-width="26"/>'
    )
    # coffee surface
    out.append(f'<ellipse cx="{CX}" cy="{top}" rx="{half}" ry="24" fill="#3B2314"/>')
    out.append(f'<ellipse cx="{CX - 34}" cy="{top - 3}" rx="38" ry="9" fill="#6B4226"/>')
    # crescent badge printed on the mug
    out.append(f'<circle cx="{CX}" cy="792" r="34" fill="{CREAM}"/>')
    out.append(f'<circle cx="{CX + 17}" cy="782" r="29" fill="{TEAL}"/>')
    # steam curls
    for dx in (-46, 8, 58):
        out.append(
            f'<path d="M {CX + dx} {top - 34} C {CX + dx - 26} {top - 74}, '
            f'{CX + dx + 26} {top - 104}, {CX + dx} {top - 146}" fill="none" '
            f'stroke="#1F7A6D" stroke-width="13" stroke-linecap="round" opacity="0.95"/>'
        )
    # front half of the orbit ring, crossing over the mug
    out.append(
        f'<path d="M {CX - 196} 790 A 196 52 0 0 0 {CX + 196} 790" fill="none" '
        f'stroke="{GOLD}" stroke-width="10" transform="rotate(-14 {CX} 790)"/>'
    )
    # satellite dot riding the orbit ring
    sx, sy = CX + 178, 742
    out.append(f'<circle cx="{sx}" cy="{sy}" r="17" fill="{ORANGE}"/>')
    out.append(f'<circle cx="{sx}" cy="{sy}" r="7" fill="{CREAM}"/>')
    return "\n".join(out)


def ribbon():
    """Motto ribbon across the foot of the patch."""
    y, h, half = 902, 76, 348
    out = [
        f'<path d="M {CX - half - 52} {y + 14} L {CX - half} {y + 14} L {CX - half} '
        f'{y + h - 6} L {CX - half - 52} {y + h - 6} L {CX - half - 24} {y + h / 2 + 4:.0f} Z" '
        f'fill="{TEAL}"/>',
        f'<path d="M {CX + half + 52} {y + 14} L {CX + half} {y + 14} L {CX + half} '
        f'{y + h - 6} L {CX + half + 52} {y + h - 6} L {CX + half + 24} {y + h / 2 + 4:.0f} Z" '
        f'fill="{TEAL}"/>',
        f'<rect x="{CX - half}" y="{y}" width="{half * 2}" height="{h}" rx="14" fill="{ORANGE}"/>',
        f'<text x="{CX}" y="{y + 52}" text-anchor="middle" font-size="37" '
        f'font-weight="900" letter-spacing="1" fill="{NAVY_DEEP}">'
        f'WE KEEP THE DARK ON SCHEDULE</text>',
    ]
    return "\n".join(out)


def arc_text():
    """Curved rim lettering, top and bottom."""
    r_top, r_bot = 438, 460
    tx1, ty1 = polar(CX, CY, r_top, -118)
    tx2, ty2 = polar(CX, CY, r_top, 118)
    bx1, by1 = polar(CX, CY, r_bot, 128)
    bx2, by2 = polar(CX, CY, r_bot, -128)
    return f"""<defs>
<path id="arcTop" d="M {f(tx1)} {f(ty1)} A {r_top} {r_top} 0 1 1 {f(tx2)} {f(ty2)}"/>
<path id="arcBot" d="M {f(bx1)} {f(by1)} A {r_bot} {r_bot} 0 0 1 {f(bx2)} {f(by2)}"/>
</defs>
<text font-size="66" font-weight="900" letter-spacing="10" fill="{CREAM}">
<textPath href="#arcTop" startOffset="50%" text-anchor="middle">NIGHT SHIFT OPERATOR</textPath>
</text>
<text font-size="40" font-weight="900" letter-spacing="5" fill="{GOLD}">
<textPath href="#arcBot" startOffset="50%" text-anchor="middle">THIRD COFFEE &#183; CHANNEL 07</textPath>
</text>"""


def build_svg():
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="1200" viewBox="0 0 1200 1200" font-family="Arial, Helvetica, sans-serif">
<title>03:47 - We Keep the Dark on Schedule</title>
<rect width="1200" height="1200" fill="{NAVY_DEEP}"/>
<circle cx="{CX}" cy="{CY}" r="540" fill="{ORANGE}"/>
<circle cx="{CX}" cy="{CY}" r="512" fill="{NAVY}"/>
<circle cx="{CX}" cy="{CY}" r="488" fill="none" stroke="{CREAM}" stroke-width="5" stroke-dasharray="14 12" opacity="0.85"/>
{stars()}
{arc_text()}
{headset()}
{clock()}
{coffee()}
{mic()}
{ribbon()}
</svg>
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if not os.path.isdir(out_dir):
        out_dir = os.getcwd()
    svg = build_svg()
    with open(os.path.join(out_dir, "card.svg"), "w", encoding="utf-8") as fh:
        fh.write(svg)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write("03:47 - We Keep the Dark on Schedule\n")
    print("wrote card.svg and entry.txt to", out_dir)


if __name__ == "__main__":
    main()
