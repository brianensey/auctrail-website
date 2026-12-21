#!/usr/bin/env python3
"""Draws the simple step pictures for /ipad/ (Dec 20, 2026). Simplified drawings, not real screenshots.
Run once: python3 make_ipad_steps.py  -> img/ipad-step-1.svg ... img/ipad-step-5.svg"""
import os

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 960, 680
GREEN = "#009A5C"
FONT = 'font-family="-apple-system,BlinkMacSystemFont,Segoe UI,Helvetica,Arial,sans-serif"'


def frame(inner):
    """An iPad in landscape: dark body, light screen."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" {FONT}>
<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="44" fill="#1C1F24" stroke="#3A3F47" stroke-width="2"/>
<rect x="34" y="34" width="{W-68}" height="{H-68}" rx="18" fill="#F2F2F7"/>
<svg x="34" y="34" width="{W-68}" height="{H-68}" viewBox="0 0 {W-68} {H-68}">{inner}</svg>
</svg>
'''


def ring(x, y, w, h, r=12):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="none" stroke="{GREEN}" stroke-width="5"/>'


def badge(n, x, y):
    return (f'<circle cx="{x}" cy="{y}" r="22" fill="{GREEN}"/>'
            f'<text x="{x}" y="{y+8}" text-anchor="middle" font-size="24" font-weight="700" fill="#fff">{n}</text>')


SW, SH = W - 68, H - 68  # screen size


def safari_bar(url="app.auctrail.com"):
    share = (f'<g transform="translate({SW-70},14)"><rect x="0" y="10" width="26" height="24" rx="4" fill="none" stroke="#007AFF" stroke-width="3"/>'
             f'<rect x="8" y="4" width="10" height="12" fill="#F9F9F9"/><path d="M13 0v20M6 7l7-7 7 7" fill="none" stroke="#007AFF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return (f'<rect width="{SW}" height="64" fill="#F9F9F9"/><line x1="0" y1="64" x2="{SW}" y2="64" stroke="#D1D1D6"/>'
            f'<rect x="{SW/2-210}" y="14" width="420" height="36" rx="10" fill="#E5E5EA"/>'
            f'<text x="{SW/2}" y="38" text-anchor="middle" font-size="17" fill="#1C1C1E">🔒 {url}</text>'
            f'<text x="28" y="40" font-size="26" fill="#007AFF">‹  ›</text>{share}')


def auctrail_page():
    rows = "".join(f'<rect x="250" y="{150+i*52}" width="540" height="40" rx="8" fill="#FFFFFF" stroke="#E5E5EA"/>' for i in range(6))
    return (f'<rect x="0" y="65" width="210" height="{SH-65}" fill="#FFFFFF"/><line x1="210" y1="65" x2="210" y2="{SH}" stroke="#E5E5EA"/>'
            f'<text x="24" y="110" font-size="26" font-weight="800" fill="#0A2239">auctrail<tspan fill="{GREEN}">.</tspan></text>'
            + "".join(f'<text x="28" y="{160+i*40}" font-size="17" fill="#54585A">{t}</text>' for i, t in enumerate(["Home", "Intake", "Approvals", "Assets", "Close out", "Reports"]))
            + f'<text x="250" y="122" font-size="24" font-weight="700" fill="#0A2239">Home</text>{rows}')


def step1():
    inner = safari_bar() + auctrail_page() + ring(SW-80, 8, 46, 48) + badge(1, SW-130, 32)
    return frame(inner)


def step2():
    items = ["Copy", "Add to Reading List", "Add Bookmark", "Add to Favorites", "Add to Home Screen", "Find on Page"]
    menu = "".join(
        f'<rect x="{SW-400}" y="{120+i*52}" width="360" height="52" fill="#FFFFFF"/>'
        f'<line x1="{SW-400}" y1="{172+i*52}" x2="{SW-40}" y2="{172+i*52}" stroke="#E5E5EA"/>'
        f'<text x="{SW-380}" y="{153+i*52}" font-size="18" fill="#1C1C1E">{t}</text>'
        f'<rect x="{SW-84}" y="{134+i*52}" width="24" height="24" rx="5" fill="none" stroke="#8E8E93" stroke-width="2"/>'
        for i, t in enumerate(items))
    head = (f'<rect x="{SW-400}" y="70" width="360" height="50" rx="14" fill="#FFFFFF"/>'
            f'<text x="{SW-380}" y="101" font-size="17" font-weight="600" fill="#1C1C1E">Auctrail</text>'
            f'<text x="{SW-290}" y="101" font-size="15" fill="#8E8E93">app.auctrail.com</text>')
    plus = f'<path d="M{SW-78} {146+4*52}h12M{SW-72} {140+4*52}v12" stroke="#8E8E93" stroke-width="2"/>'
    inner = (safari_bar() + auctrail_page() + f'<rect width="{SW}" height="{SH}" fill="#000" opacity=".25"/>'
             + f'<rect x="{SW-410}" y="62" width="380" height="440" rx="16" fill="#F2F2F7"/>' + head + menu + plus
             + ring(SW-404, 118 + 4 * 52, 368, 56, 10) + badge(2, SW-440, 146 + 4 * 52))
    return frame(inner)


def step3():
    sheet_x, sheet_w = SW/2-260, 520
    icon = (f'<rect x="{sheet_x+30}" y="150" width="72" height="72" rx="16" fill="#071827"/>'
            f'<text x="{sheet_x+52}" y="200" font-size="40" font-weight="800" fill="#fff">a</text><circle cx="{sheet_x+82}" cy="196" r="5" fill="{GREEN}"/>')
    toggle = (f'<rect x="{sheet_x+sheet_w-90}" y="270" width="56" height="32" rx="16" fill="#34C759"/>'
              f'<circle cx="{sheet_x+sheet_w-50}" cy="286" r="13" fill="#fff"/>')
    inner = (f'<rect width="{SW}" height="{SH}" fill="#C7C7CC"/>'
             f'<rect x="{sheet_x}" y="60" width="{sheet_w}" height="300" rx="16" fill="#F2F2F7"/>'
             f'<text x="{sheet_x+24}" y="104" font-size="18" fill="#007AFF">Cancel</text>'
             f'<text x="{SW/2}" y="104" text-anchor="middle" font-size="18" font-weight="600" fill="#1C1C1E">Add to Home Screen</text>'
             f'<text x="{sheet_x+sheet_w-24}" y="104" text-anchor="end" font-size="18" font-weight="700" fill="#007AFF">Add</text>'
             f'<rect x="{sheet_x+16}" y="130" width="{sheet_w-32}" height="112" rx="12" fill="#FFFFFF"/>' + icon
             + f'<text x="{sheet_x+124}" y="180" font-size="20" fill="#1C1C1E">Auctrail</text>'
             f'<text x="{sheet_x+124}" y="206" font-size="15" fill="#8E8E93">app.auctrail.com</text>'
             f'<rect x="{sheet_x+16}" y="256" width="{sheet_w-32}" height="60" rx="12" fill="#FFFFFF"/>'
             f'<text x="{sheet_x+36}" y="293" font-size="18" fill="#1C1C1E">Open as Web App</text>' + toggle
             + ring(sheet_x+sheet_w-76, 78, 64, 36, 8) + badge(3, sheet_x+sheet_w+30, 96)
             + ring(sheet_x+sheet_w-100, 262, 76, 48, 18))
    return frame(inner)


def step4():
    cols, icons = 8, []
    for r in range(3):
        for c in range(cols):
            x, y = 70 + c * 104, 70 + r * 130
            if (r, c) == (1, 3):
                icons.append(f'<rect x="{x}" y="{y}" width="72" height="72" rx="16" fill="#071827"/>'
                             f'<text x="{x+22}" y="{y+50}" font-size="40" font-weight="800" fill="#fff">a</text><circle cx="{x+52}" cy="{y+46}" r="5" fill="{GREEN}"/>'
                             f'<text x="{x+36}" y="{y+96}" text-anchor="middle" font-size="14" fill="#fff">Auctrail</text>'
                             + ring(x-10, y-10, 92, 116, 18) + badge(4, x+100, y+10))
            else:
                icons.append(f'<rect x="{x}" y="{y}" width="72" height="72" rx="16" fill="#FFFFFF" opacity=".35"/>')
    inner = (f'<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0A2239"/><stop offset="1" stop-color="#1E4A6B"/></linearGradient></defs>'
             f'<rect width="{SW}" height="{SH}" fill="url(#bg)"/>' + "".join(icons)
             + f'<rect x="{SW/2-230}" y="{SH-110}" width="460" height="88" rx="28" fill="#FFFFFF" opacity=".25"/>')
    return frame(inner)


def step5():
    nav = ["Home", "Intake", "Scan", "Approvals", "Assets", "Close out", "Reports", "Settings"]
    links = ""
    for i, t in enumerate(nav):
        y = 140 + i * 44
        if t == "Scan":
            links += f'<rect x="12" y="{y-28}" width="186" height="40" rx="8" fill="#E8F5EE"/><text x="28" y="{y}" font-size="18" font-weight="700" fill="#0A2239">Scan</text>'
            links += ring(8, y - 32, 194, 48, 10) + badge(5, 230, y - 8)
        else:
            links += f'<text x="28" y="{y}" font-size="17" fill="#54585A">{t}</text>'
    cam = (f'<rect x="300" y="110" width="360" height="360" rx="14" fill="#111"/>'
           f'<rect x="360" y="170" width="240" height="240" rx="18" fill="none" stroke="#fff" stroke-width="5" opacity=".85"/>'
           f'<g fill="#fff"><rect x="430" y="240" width="30" height="30"/><rect x="500" y="240" width="30" height="30"/><rect x="430" y="310" width="30" height="30"/><rect x="480" y="290" width="14" height="14"/><rect x="505" y="315" width="14" height="14"/></g>'
           f'<text x="300" y="92" font-size="24" font-weight="700" fill="#0A2239">Scan</text>'
           f'<text x="300" y="500" font-size="15" fill="#54585A">Point the camera at an Auctrail tag to open the item.</text>')
    inner = (f'<rect width="{SW}" height="{SH}" fill="#F7F8FA"/><rect width="210" height="{SH}" fill="#FFFFFF"/><line x1="210" y1="0" x2="210" y2="{SH}" stroke="#E5E5EA"/>'
             f'<text x="24" y="70" font-size="26" font-weight="800" fill="#0A2239">auctrail<tspan fill="{GREEN}">.</tspan></text>' + links + cam)
    return frame(inner)


for n, f in enumerate([step1, step2, step3, step4, step5], 1):
    with open(os.path.join(HERE, "img", f"ipad-step-{n}.svg"), "w") as out:
        out.write(f())
print("made 5 step pictures")
