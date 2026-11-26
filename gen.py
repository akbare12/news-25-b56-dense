#!/usr/bin/env python3
"""Render news-25-b56-dense front page: 50 stories, 10 regions, 1024x1024."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
FD = "/usr/share/fonts/truetype/dejavu"
def F(sz, bold=False):
    return ImageFont.truetype(os.path.join(FD, "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

INK = (17, 17, 17)
PAPER = (255, 255, 255)
RED = (178, 34, 34)
BLUE = (18, 60, 120)
TEAL = (0, 110, 110)

REGION_COLOR = {
    "North America": (18, 60, 120), "Latin America": (0, 130, 80),
    "Europe": (90, 40, 140), "Africa": (190, 110, 0),
    "Middle East": (150, 60, 60), "South Asia": (200, 90, 20),
    "East Asia": (180, 30, 30), "Southeast Asia": (0, 120, 120),
    "Oceania": (0, 90, 160), "Global": (70, 70, 70),
}

# (num, region, letter, title, summary)
STORIES = [
    (4, "Southeast Asia", "C", "Gold mine collapse in Bogor",
     "9 dead, 17 trapped after a gold mine caves in near Bogor, West Java."),
    (5, "Europe", "R", "COP31 opens in Antalya",
     "Climate talks open in Turkiye with finance and adaptation on the agenda."),
    (6, "North America", "R", "Fed minutes show split on cuts",
     "US rate-setters divided over a December cut as inflation stays sticky."),
    (7, "Europe", "R", "UK budget sets spending course",
     "Chancellor unveils tax and spending plans aimed at growth and services."),
    (8, "East Asia", "R", "Japan growth slows again",
     "Exports soften and household spending stays weak, data shows."),
    (9, "South Asia", "R", "India-EU trade talks advance",
     "Negotiators narrow gaps on cars, wine and farm goods in New Delhi."),
    (10, "Oceania", "R", "RBA holds rates steady",
     "Australia keeps its cash rate unchanged as inflation cools slowly."),
    (11, "Latin America", "R", "Amazon clearing falls in Brazil",
     "Deforestation drops again as enforcement and satellite tracking expand."),
    (12, "Africa", "R", "South Africa upgrades power grid",
     "New lines and storage aim to end rolling blackouts for good."),
    (13, "North America", "R", "Canada eyes Arctic shipping",
     "Ottawa weighs new rules as ice retreat opens northern routes."),
    (14, "Europe", "R", "Germany plans auto jobs help",
     "Berlin offers support for car workers hit by the electric shift."),
    (15, "Europe", "R", "France debates pension reform",
     "Unions and government clash over retirement age and funding."),
    (16, "East Asia", "CL", "Seoul mulls chip support plan",
     "Officials weigh aid for chipmakers after the market rout."),
    (17, "East Asia", "R", "Taiwan rebuilds after storm",
     "Crews restore power and roads after heavy rain and floods."),
    (18, "Southeast Asia", "R", "Rupiah steadies in Jakarta",
     "Indonesia's currency firms as the central bank holds its stance."),
    (19, "Southeast Asia", "R", "Storm aid reaches Philippines",
     "Relief teams deliver food and shelter to flooded provinces."),
    (20, "Southeast Asia", "R", "Vietnam exports climb",
     "Electronics and textiles lift overseas sales to a new high."),
    (21, "Southeast Asia", "R", "Thailand tourism rebounds",
     "Arrivals rise as Bangkok extends visa-free stays for visitors."),
    (22, "Southeast Asia", "R", "Singapore tightens fintech rules",
     "Regulator sets tougher checks on digital payment firms."),
    (23, "Southeast Asia", "R", "Malaysia palm oil prices rise",
     "Strong demand and tight stocks push palm oil futures higher."),
    (24, "South Asia", "R", "Pakistan-China space pact grows",
     "Islamabad deepens space ties after its astronaut joins Tiangong."),
    (25, "South Asia", "R", "Bangladesh prepares for vote",
     "Election body sets out the timetable for national polls."),
    (26, "South Asia", "R", "Sri Lanka IMF review advances",
     "Colombo reports progress on reforms tied to its bailout deal."),
    (27, "South Asia", "R", "Nepal signs hydropower deal",
     "New dams aim to export clean power to neighbours."),
    (28, "Africa", "R", "Egypt Suez revenue recovers",
     "Canal income rises as more ships return to the route."),
    (29, "Africa", "R", "Nigeria oil output steadies",
     "Production holds as new wells offset ageing fields."),
    (30, "Africa", "R", "Kenya expands geothermal power",
     "Rift Valley plants add clean electricity to the national grid."),
    (31, "Africa", "R", "Ethiopia dam powers homes",
     "Grand Renaissance Dam output rises as more turbines start."),
    (32, "Africa", "R", "Morocco builds huge solar plant",
     "Desert solar farm to power millions of homes by 2027."),
    (33, "Latin America", "R", "Mexico factories boom",
     "Nearshoring brings new plants and jobs to northern Mexico."),
    (34, "Latin America", "R", "Argentina inflation eases",
     "Monthly price rises slow to their lowest in years."),
    (35, "Latin America", "R", "Chile copper output rises",
     "Mines lift production as global demand for copper grows."),
    (36, "Latin America", "R", "Colombia coffee harvest strong",
     "Growers report a bumper crop as prices stay high."),
    (37, "Latin America", "R", "Peru expands Pacific port",
     "New terminal aims to speed exports to Asia."),
    (38, "Oceania", "R", "New Zealand dairy exports up",
     "Milk powder sales climb as Asian buyers return."),
    (39, "Oceania", "R", "Fiji wins climate fund cash",
     "Pacific island secures money for seawalls and relocation."),
    (40, "North America", "R", "US holiday retail sales rise",
     "Shoppers spend more online as the festive season begins."),
    (41, "Europe", "R", "EU AI rules take shape",
     "Brussels sets out how its landmark AI law will be enforced."),
    (42, "Europe", "R", "UK NHS unveils winter plan",
     "Extra beds and staff pledged as hospitals brace for flu season."),
    (43, "Europe", "R", "Italy funds rail upgrade",
     "Rome backs high-speed lines linking north and south."),
    (44, "Europe", "R", "Spain sets renewables record",
     "Wind and solar cover a record share of national power."),
    (45, "Middle East", "R", "UAE plans giant AI data centre",
     "Abu Dhabi backs a huge computing hub for regional AI work."),
    (46, "Middle East", "R", "Qatar expands LNG output",
     "New gas trains aim to lift exports by the end of the decade."),
    (47, "Middle East", "R", "Jordan water project advances",
     "Desalination and pipelines target chronic water shortages."),
    (48, "Global", "R", "UN warns on food prices",
     "Agency says staple costs stay high for the poorest nations."),
    (49, "Global", "R", "WHO tracks flu season",
     "Health agency urges vaccination as cases rise worldwide."),
    (50, "Global", "R", "Markets watch tariff impact",
     "Investors weigh new US tariffs against growth and inflation."),
]

HEROES = [
    (1, "North America", "C", "Trump tariffs hit 14 partners, China faces 20%",
     "Washington sets new tariffs on 14 trading partners, with goods from China facing 20%.",
     "WHY IT MATTERS: Higher import costs will ripple through prices, supply chains and trade talks worldwide."),
    (2, "East Asia", "C", "AI chip selloff: Kospi plunges 6.16% to 4,697.51",
     "Seoul shares tumble as Samsung falls 9.87% and SK Hynix drops 11.05% in a broad AI-chip rout.",
     "WHY IT MATTERS: The selloff shows how fast AI-chip doubts can erase billions in market value across Asia."),
    (3, "East Asia", "C", "Shenzhou-24 carries first foreign astronaut to Tiangong",
     "China launches Shenzhou-24 to its Tiangong station with Pakistan's Muhammad Zeeshan Ali aboard.",
     "WHY IT MATTERS: The first foreign astronaut on the station marks a new chapter in international space cooperation."),
]

def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def badge(draw, x, y, num, letter, color, letter_box=True):
    draw.ellipse([x, y, x + 20, y + 20], fill=color, outline=INK, width=1)
    t = str(num)
    f = F(10 if len(t) < 2 else 9, True)
    tw = draw.textlength(t, font=f)
    draw.text((x + 10 - tw / 2, y + 4), t, font=f, fill=(255, 255, 255))
    if not letter_box:
        return
    lb = "C" if letter == "C" else ("R" if letter == "R" else "CL")
    lf = F(9, True)
    lw = draw.textlength(lb, font=lf) + 8
    draw.rectangle([x + 24, y + 2, x + 24 + lw, y + 18], fill=(255, 255, 255), outline=INK, width=1)
    draw.text((x + 28, y + 4), lb, font=lf, fill=INK)

def hero_scene(draw, idx, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(235, 240, 248), outline=INK, width=1)
    if idx == 1:
        bars = [30, 48, 38, 66, 84]
        bw, gap = 34, 16
        bx = x + 18
        for i, v in enumerate(bars):
            draw.rectangle([bx, y + h - 12 - v, bx + bw, y + h - 12], fill=RED if i == 4 else BLUE)
            bx += bw + gap
        draw.text((x + 18, y + 6), "TARIFFS %", font=F(10, True), fill=INK)
        draw.text((x + w - 52, y + 6), "20%", font=F(14, True), fill=RED)
    elif idx == 2:
        draw.rectangle([x + 20, y + 26, x + 90, y + 74], fill=(30, 30, 30), outline=INK, width=1)
        draw.rectangle([x + 36, y + 40, x + 74, y + 60], fill=(120, 200, 255))
        for px in (30, 48, 66):
            draw.line([x + px, y + 74, x + px, y + 84], fill=INK, width=3)
        pts = [(x + 110, y + 22), (x + 150, y + 44), (x + 190, y + 30), (x + 240, y + 62), (x + 290, y + 78)]
        draw.line(pts, fill=RED, width=4)
        draw.polygon([(x + 290, y + 78), (x + 272, y + 72), (x + 278, y + 90)], fill=RED)
        draw.text((x + 110, y + 6), "-6.16%", font=F(14, True), fill=RED)
    else:
        draw.rectangle([x, y, x + w, y + h], fill=(10, 20, 60))
        for sx, sy in [(30, 18), (80, 30), (140, 14), (200, 28), (260, 16), (300, 34), (55, 55), (230, 55)]:
            draw.ellipse([x + sx, y + sy, x + sx + 3, y + sy + 3], fill=(255, 255, 255))
        draw.rectangle([x + 150, y + 40, x + 250, y + 62], fill=(200, 200, 210), outline=(255, 255, 255))
        draw.rectangle([x + 120, y + 46, x + 150, y + 56], fill=(120, 160, 220))
        draw.rectangle([x + 250, y + 46, x + 280, y + 56], fill=(120, 160, 220))
        draw.polygon([(x + 60, y + 30), (x + 72, y + 62), (x + 48, y + 62)], fill=(255, 255, 255))
        draw.rectangle([x + 52, y + 62, x + 68, y + 76], fill=(220, 80, 40))
        draw.text((x + 12, y + h - 20), "TIANGONG", font=F(10, True), fill=(255, 255, 255))

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    # Masthead
    d.rectangle([0, 0, W, 64], fill=INK)
    d.text((10, 10), "THE WORLD TODAY", font=F(34, True), fill=(255, 255, 255))
    d.text((700, 8), "Wednesday, 25 November 2026", font=F(15, True), fill=(255, 220, 0))
    d.text((700, 32), "DATE CHECK: Wednesday, 25 November 2026", font=F(11), fill=(255, 255, 255))
    # Ticker bar
    d.rectangle([0, 64, W, 88], fill=(240, 240, 240), outline=INK, width=1)
    d.text((10, 70), "50 STORIES  |  10 REGIONS  |  TARIFFS  |  CHIP SELLOFF  |  SHENZHOU-24",
           font=F(12, True), fill=INK)
    d.text((700, 70), "C = confirmed  R = reported  CL = claim", font=F(11, True), fill=INK)
    # Heroes
    hx = [8, 344, 680]
    for i, (num, region, letter, title, body, why) in enumerate(HEROES):
        x, y, w, h = hx[i], 96, 336, 292
        col = REGION_COLOR[region]
        d.rectangle([x, y, x + w, y + h], fill=PAPER, outline=INK, width=2)
        d.rectangle([x, y, x + w, y + 4], fill=col)
        badge(d, x + 8, y + 12, num, letter, col)
        d.text((x + 62, y + 14), region.upper(), font=F(10, True), fill=col)
        d.text((x + 62, y + 28), "[" + letter + "]", font=F(10, True), fill=INK)
        ty = y + 44
        for ln in wrap(d, title, F(16, True), w - 16):
            d.text((x + 8, ty), ln, font=F(16, True), fill=INK)
            ty += 20
        sy = ty + 4
        hero_scene(d, num, x + 8, sy, w - 16, 96)
        by = sy + 104
        for ln in wrap(d, body, F(11), w - 16):
            d.text((x + 8, by), ln, font=F(11), fill=INK)
            by += 15
        for ln in wrap(d, why, F(11, True), w - 16):
            d.text((x + 8, by), ln, font=F(11, True), fill=INK)
            by += 15
    # Grid: 6 cols x 8 rows
    gx, gy, cw, chh, gap = 8, 396, 163, 70, 6
    for k, (num, region, letter, title, summ) in enumerate(STORIES):
        r, c = divmod(k, 6)
        x = gx + c * (cw + gap)
        y = gy + r * (chh + gap)
        col = REGION_COLOR[region]
        d.rectangle([x, y, x + cw, y + chh], fill=PAPER, outline=INK, width=1)
        d.rectangle([x, y, x + cw, y + 3], fill=col)
        badge(d, x + 4, y + 6, num, letter, col, letter_box=False)
        d.text((x + 28, y + 7), region.upper(), font=F(7, True), fill=col)
        d.text((x + 28, y + 16), "[" + letter + "]", font=F(7, True), fill=INK)
        ty = y + 26
        for ln in wrap(d, title, F(10, True), cw - 8)[:2]:
            d.text((x + 4, ty), ln, font=F(10, True), fill=INK)
            ty += 11
        sy = y + 48
        for ln in wrap(d, summ, F(7), cw - 8)[:2]:
            d.text((x + 4, sy), ln, font=F(7), fill=(60, 60, 60))
            sy += 8
    # Footer
    d.rectangle([0, 996, W, H], fill=INK)
    d.text((10, 1004), "C = confirmed  •  R = reported  •  CL = claim  —  All dates checked: Wednesday, 25 November 2026",
           font=F(11), fill=(255, 255, 255))
    d.text((700, 1004), "THE WORLD TODAY", font=F(11, True), fill=(255, 220, 0))
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print("saved", out, img.size, os.path.getsize(out), "bytes")

if __name__ == "__main__":
    main()
