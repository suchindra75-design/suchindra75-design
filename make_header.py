"""Draws header.svg: the name as outlines, lit by one lamp. Needs PyQt6 and a bold font file as the argument."""
import sys
from PyQt6.QtGui import QFont, QGuiApplication, QPainterPath, QRawFont

app = QGuiApplication(["header", "-platform", "offscreen"])


def words(text, x, y, size, track):
    font, out = QRawFont(sys.argv[1], size, QFont.HintingPreference.PreferNoHinting), []
    ids = font.glyphIndexesForString(text)
    for g, step in zip(ids, font.advancesForGlyphIndexes(ids)):
        path, i = font.pathForGlyph(g), 0
        while i < path.elementCount():
            e = [path.elementAt(j) for j in range(i, min(i + 3, path.elementCount()))]
            curve = e[0].type == QPainterPath.ElementType.CurveToElement
            use = e if curve else e[:1]
            letter = "C" if curve else "M" if e[0].type == QPainterPath.ElementType.MoveToElement else "L"
            out.append(letter + " ".join(f"{x + p.x:.1f} {y + p.y:.1f}" for p in use))
            i += len(use)
        x += step.x() + track * size
    return "".join(out), x


a, ax = words("Suchindra", 64, 236, 172, -.035)
b, bx = words("Denduluri", 64, 396, 172, -.035)
print(round(ax), round(bx))
name = f'<path d="{a}"/><path d="{b}"/>'
open("header.svg", "w").write(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 480" role="img" aria-label="Suchindra Denduluri">
<style>
.swing{{transform-origin:1040px -40px;animation:swing 7s ease-in-out infinite}}
.lit{{animation:on 1.9s .5s backwards}}
@keyframes on{{0%{{opacity:1}}14%{{opacity:.08}}30%{{opacity:.1}}35%{{opacity:.75}}41%{{opacity:.15}}50%{{opacity:.2}}100%{{opacity:1}}}}
@keyframes swing{{0%,100%{{transform:rotate(.9deg)}}50%{{transform:rotate(-.9deg)}}}}
@media (prefers-reduced-motion:reduce){{.swing,.lit{{animation:none}}}}
</style>
<defs>
<radialGradient id="pool" gradientUnits="userSpaceOnUse" cx="1040" cy="214" r="760" gradientTransform="translate(0 40) scale(1 .82)"><stop offset="0" stop-color="#FFD08A" stop-opacity=".95"/><stop offset=".16" stop-color="#E9A24C" stop-opacity=".6"/><stop offset=".45" stop-color="#A8692A" stop-opacity=".25"/><stop offset="1" stop-color="#5A3A1C" stop-opacity="0"/></radialGradient>
<radialGradient id="ink" gradientUnits="userSpaceOnUse" cx="1040" cy="230" r="1040"><stop offset="0" stop-color="#FFF4DC"/><stop offset=".45" stop-color="#FBE9C8"/><stop offset="1" stop-color="#D9C7A4"/></radialGradient>
<linearGradient id="shade"><stop offset="0" stop-color="#BFB398"/><stop offset=".3" stop-color="#FBF4E2"/><stop offset=".62" stop-color="#E9DEC5"/><stop offset="1" stop-color="#A89C80"/></linearGradient>
<filter id="soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="16"/></filter>
<filter id="wall" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".018 .03" numOctaves="4" seed="4"/><feDiffuseLighting surfaceScale="5" lighting-color="#fff"><feDistantLight azimuth="-70" elevation="58"/></feDiffuseLighting></filter>
<clipPath id="below"><path d="M-200 206H1500V760H-200z"/></clipPath>
<clipPath id="card"><rect width="1280" height="480" rx="20"/></clipPath>
</defs>
<g clip-path="url(#card)">
<rect width="1280" height="480" fill="#10181C"/>
<g fill="#4B5253">{name}</g>
<g class="lit">
<g class="swing"><g clip-path="url(#below)"><path d="M978 200-420 640H1700L1102 200z" fill="url(#pool)" filter="url(#soft)"/></g></g>
<g fill="url(#ink)">{name}</g>
</g>
<rect width="1280" height="480" filter="url(#wall)" opacity=".34" style="mix-blend-mode:multiply"/>
<g class="swing">
<path d="M1040-60V84" stroke="#05080A" stroke-width="7"/>
<ellipse cx="1040" cy="207" rx="50" ry="17" fill="#6F6A5C"/><ellipse class="lit" cx="1040" cy="207" rx="50" ry="17" fill="#FFF6DF"/>
<path d="M1003 92h74c36 23 70 66 84 100q4 14-14 14H933q-18 0-14-14c14-34 48-77 84-100z" fill="url(#shade)"/>
<path d="M1023 78h34v20h-34z" fill="#05080A"/>
</g>
</g>
</svg>
''')
