
import json
from pathlib import Path
from html import escape

ROOT = Path(__file__).resolve().parent.parent

stats = json.loads(
    (ROOT / "assets/stats.json").read_text(encoding="utf-8")
)

WIDTH = 1000
HEIGHT = 840

elements = []


def add(content):
    elements.append(content)


def rect(x, y, w, h, fill, radius=24, stroke="#ffffff20"):
    add(f'''
    <rect x="{x}" y="{y}" width="{w}" height="{h}"
          rx="{radius}" fill="{fill}" stroke="{stroke}"/>
    ''')


def text(x, y, value, size=24, color="#ffffff",
         weight=700, anchor="start"):
    add(f'''
    <text x="{x}" y="{y}"
          font-family="Arial, Helvetica, sans-serif"
          font-size="{size}" font-weight="{weight}"
          fill="{color}" text-anchor="{anchor}">
        {escape(str(value))}
    </text>
    ''')


def compact(value):
    if value >= 1000000:
        return f"{value / 1000000:.1f}M"
    if value >= 1000:
        return f"{value / 1000:.1f}K"
    return str(value)


def gradient(name, first, second):
    return f'''
    <linearGradient id="{name}" x1="0%" y1="0%"
                    x2="100%" y2="100%">
        <stop offset="0%" stop-color="{first}"/>
        <stop offset="100%" stop-color="{second}"/>
    </linearGradient>
    '''


add(f'''
<svg xmlns="http://www.w3.org/2000/svg"
     width="{WIDTH}" height="{HEIGHT}"
     viewBox="0 0 {WIDTH} {HEIGHT}">

<defs>
    {gradient("gold", "#FFE3A3", "#E59A46")}
    {gradient("teal", "#086C64", "#082C30")}
    {gradient("purple", "#8C39DF", "#1C103F")}
    {gradient("blue", "#0757AD", "#09254B")}
    {gradient("green", "#087B3C", "#061D13")}
    {gradient("indigo", "#779CFF", "#4138C5")}
    {gradient("pink", "#A51E60", "#290E2C")}
    {gradient("dark", "#1B202C", "#0D1018")}

    <pattern id="dots" width="10" height="10"
             patternUnits="userSpaceOnUse">
        <circle cx="2" cy="2" r="1"
                fill="#FFFFFF" opacity="0.08"/>
    </pattern>

    <radialGradient id="glow">
        <stop offset="0%" stop-color="#FFFFFF"
              stop-opacity="0.25"/>
        <stop offset="100%" stop-color="#FFFFFF"
              stop-opacity="0"/>
    </radialGradient>
</defs>
''')

# Main background
rect(0, 0, WIDTH, HEIGHT, "#080B12", 28)

# Header
text(24, 40, stats["display_name"], 29)
text(25, 65, "SOFTWARE ENGINEERING / DEVOPS / DESIGN",
     13, "#94A3B8", 500)

rect(805, 22, 170, 36, "#14251E", 18, "#235B3D")
add('<circle cx="825" cy="40" r="5" fill="#4ADE80"/>')
text(839, 45, "GitHub Dashboard", 13, "#A7F3D0")

# ==========================================
# CARD 1 — CURRENT STREAK
# ==========================================

rect(20, 90, 230, 190, "url(#gold)")

add('''
<path d="M20 235 L85 174 L160 240
         L204 197 L250 230 L250 258
         Q250 280 225 280 H45
         Q20 280 20 255 Z" fill="#354458"/>

<path d="M20 260 L85 205 L155 268
         L220 230 L250 250 L250 258
         Q250 280 225 280 H45
         Q20 280 20 255 Z" fill="#101B32"/>

<circle cx="85" cy="147" r="7" fill="#152536"/>
<rect x="77" y="157" width="16" height="26"
      rx="6" fill="#F28B24"/>
<path d="M81 181 L78 201 M89 181 L94 201"
      stroke="#172433" stroke-width="5"
      stroke-linecap="round"/>
''')

text(230, 149, stats["current_streak"],
     58, "#10131B", 900, "end")

text(230, 246, "Current", 22, "#FFFFFF", 800, "end")
text(230, 269, "Streak", 22, "#FFFFFF", 800, "end")

# ==========================================
# CARD 2 — REPOSITORIES
# ==========================================

rect(265, 90, 230, 190, "url(#teal)")

add('''
<g transform="rotate(-8 400 170)">
    <rect x="360" y="110" width="92" height="76"
          rx="10" fill="#B5F5E9"/>
    <path d="M373 128 H438 M373 141 H425"
          stroke="#309F91" stroke-width="4"/>
    <rect x="347" y="145" width="120" height="72"
          rx="12" fill="#16BDAA"/>
    <circle cx="407" cy="181" r="15" fill="#08695E"/>
</g>
''')

text(285, 222, stats["repositories"], 56)
text(285, 258, "Repositories", 23)

# ==========================================
# CARD 3 — LONGEST STREAK
# ==========================================

rect(510, 90, 470, 190, "url(#purple)")

add('''
<ellipse cx="735" cy="180" rx="220" ry="100"
         fill="url(#glow)"/>

<path d="M511 246 L620 190 L745 257
         L865 198 L979 244 L979 258
         Q979 280 956 280 H534
         Q511 280 511 258 Z" fill="#25124B"/>

<circle cx="580" cy="167" r="40" fill="#A855F7"/>
<circle cx="580" cy="167" r="24" fill="#E9D5FF"/>

<path d="M555 215 H605 L617 253 H543 Z"
      fill="#51198C" stroke="#C084FC"
      stroke-width="3"/>
''')

text(760, 127, "Longest Streak", 21,
     "#FFFFFF", 700, "middle")
text(760, 222, stats["longest_streak"], 83,
     "#FFFFFF", 900, "middle")
text(760, 256, "Consistency & commits", 15,
     "#E9D5FF", 500, "middle")

# ==========================================
# CARD 4 — CONTRIBUTION HEATMAP
# ==========================================

rect(20, 295, 715, 200, "url(#blue)")

text(377, 325, "Contribution Heatmap", 21,
     "#FFFFFF", 700, "middle")

weeks = stats["contribution_calendar"]

palette = {
    "#ebedf0": "#17365B",
    "#9be9a8": "#195FA0",
    "#40c463": "#168DD2",
    "#30a14e": "#30B5F4",
    "#216e39": "#89DCFF"
}

cell_gap = 3
cell_size = min(10, (675 - cell_gap * (len(weeks) - 1))
                / max(len(weeks), 1))

step = cell_size + cell_gap

for column, week in enumerate(weeks):
    for day in week["contributionDays"]:
        x = 39 + column * step
        y = 345 + day["weekday"] * step

        color = palette.get(
            day["color"].lower(),
            "#168DD2" if day["contributionCount"] else "#17365B"
        )

        add(f'''
        <rect x="{x}" y="{y}"
              width="{cell_size}" height="{cell_size}"
              rx="2" fill="{color}">
            <title>{day["contributionCount"]} contributions
                   - {day["date"]}</title>
        </rect>
        ''')

text(40, 475, "LAST 12 MONTHS", 11, "#B4D5F8", 600)

text(580, 475, "Less", 11, "#B4D5F8", 500)

for i, color in enumerate(palette.values()):
    rect(612 + i * 14, 464, 10, 10, color, 2, "none")

text(690, 475, "More", 11, "#B4D5F8", 500)

# ==========================================
# CARD 5 — TOTAL CONTRIBUTIONS
# ==========================================

rect(750, 295, 230, 365, "url(#green)")

add('''
<path d="M865 315 V369"
      stroke="#659D7C" stroke-width="3"/>

<path d="M830 385 L900 385 L949 540 H781 Z"
      fill="#29D66F" opacity="0.17"/>

<ellipse cx="865" cy="385" rx="35" ry="8"
         fill="#63F39A"/>

<circle cx="865" cy="465" r="25" fill="#071B13"/>

<path d="M817 540 A48 48 0 0 1 913 540 Z"
      fill="#071B13"/>
''')

text(770, 600, compact(stats["total_contributions"]),
     58, "#FFFFFF", 900)

text(770, 634, "Contributions", 23)

# ==========================================
# CARD 6 — DEVELOPER WORKSPACE
# ==========================================

rect(20, 510, 230, 310, "url(#dark)")
text(40, 540, "DEVELOPER MODE", 12, "#94A3B8")

# Monitor
rect(40, 565, 190, 115, "#070D14", 9, "#697586")

for i, color in enumerate(["#F87171", "#FACC15", "#4ADE80"]):
    add(f'<circle cx="{52 + i * 11}" cy="577" r="3" fill="{color}"/>')

text(89, 581, "workspace.ts", 9, "#94A3B8", 500)

colors = [
    "#38BDF8", "#C084FC", "#4ADE80",
    "#FBBF24", "#F472B6", "#A5B4FC"
]

for i in range(8):
    x = 53 + (i % 3) * 12
    y = 596 + i * 8
    w = 35 + (i * 17) % 100
    rect(x, y, w, 4, colors[i % len(colors)], 2, "none")

# Monitor stand
rect(125, 680, 20, 25, "#64748B", 2, "none")
rect(100, 705, 70, 7, "#64748B", 3, "none")

# Desk and keyboard
add('''
<path d="M20 725 H250 L250 770 H20 Z" fill="#202733"/>
<path d="M73 735 H190 L203 757 H60 Z"
      fill="#485260" stroke="#718096"/>
<ellipse cx="218" cy="745" rx="8" ry="12"
         fill="#66717E"/>
''')

rect(35, 780, 200, 29, "#090E15", 15, "#445063")
add('<circle cx="50" cy="794" r="4" fill="#4ADE80"/>')

text(139, 799, stats["username"], 14,
     "#FFFFFF", 700, "middle")

# ==========================================
# CARD 7 — PROGRAMMING LANGUAGES
# ==========================================

rect(265, 510, 470, 150, "url(#dark)")
rect(265, 510, 470, 150, "url(#dots)", 24, "none")

text(285, 538, "Programming Languages", 17)

languages = stats["languages"][:4]

badge_colors = [
    "#2563EB", "#0891B2",
    "#EA850C", "#16A34A"
]

for i, language in enumerate(languages):
    column = i % 2
    row = i // 2

    x = 285 + column * 220
    y = 550 + row * 51

    rect(x, y, 202, 28, badge_colors[i], 14, "none")

    text(x + 101, y + 19, language["name"],
         14, "#FFFFFF", 700, "middle")

    label = (
        f'{language["repositories"]} repos'
        f' / {language["percentage"]}%'
    )

    text(x + 101, y + 42, label,
         11, "#CBD5E1", 500, "middle")

if not languages:
    text(500, 600, "No language data available", 16,
         "#94A3B8", 500, "middle")

# ==========================================
# CARD 8 — COMMITS
# ==========================================

rect(265, 675, 230, 145, "url(#green)")

for i in range(5):
    add(f'''
    <path d="M{275 + i * 20} 680
             Q{360 + i * 15} 735 {300 + i * 20} 815"
          fill="none" stroke="#34D399"
          stroke-width="2" opacity="0.25"/>
    ''')

text(380, 750, compact(stats["commits"]), 55,
     "#FFFFFF", 900, "middle")
text(380, 790, "Commits", 22,
     "#FFFFFF", 700, "middle")

# ==========================================
# CARD 9 — FORKS
# ==========================================

rect(510, 675, 225, 145, "url(#indigo)")

add('''
<g opacity="0.28" fill="#B4C6FF"
   stroke="#B4C6FF" stroke-width="8">
    <circle cx="555" cy="710" r="18"/>
    <circle cx="690" cy="710" r="18"/>
    <path d="M555 710 V750 H690 V710
             M622 750 V805" fill="none"/>
</g>
''')

text(622, 707, "Forked Repos", 18,
     "#FFFFFF", 700, "middle")
text(622, 783, f'{stats["forks"]:02d}', 65,
     "#FFFFFF", 900, "middle")

# ==========================================
# CARD 10 — ONGOING PROJECTS
# ==========================================

rect(750, 675, 230, 145, "url(#pink)")

add('''
<g transform="rotate(-12 802 746)">
    <rect x="771" y="704" width="62" height="90"
          rx="10" fill="#F472B6"/>
    <circle cx="802" cy="749" r="13"
            fill="#9D174D"/>
</g>
''')

text(955, 750, f'{stats["ongoing_projects"]:02d}',
     58, "#FFFFFF", 900, "end")

text(955, 790, "Ongoing", 22,
     "#FFFFFF", 700, "end")

# Close SVG
add("</svg>")

output = ROOT / "assets/dashboard.svg"

output.write_text(
    "\n".join(elements),
    encoding="utf-8"
)

print("Dashboard generated successfully!")
print(f"Saved to: {output}")
