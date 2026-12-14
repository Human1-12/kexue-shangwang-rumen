import cairosvg,sys
def svg(accent):
    units=''
    for i in range(3):
        y=40+i*78
        units+=f'''<rect x="36" y="{y}" width="184" height="64" rx="12" fill="url(#u)"/>
<rect x="36" y="{y}" width="184" height="64" rx="12" fill="none" stroke="#0B1220" stroke-opacity="0.35" stroke-width="2"/>
<rect x="52" y="{y+24}" width="70" height="8" rx="4" fill="#5B6B85"/>
<rect x="52" y="{y+38}" width="46" height="8" rx="4" fill="#5B6B85"/>
<circle cx="176" cy="{y+32}" r="8" fill="#34D399"/><circle cx="176" cy="{y+32}" r="13" fill="#34D399" fill-opacity="0.25"/>
<circle cx="200" cy="{y+32}" r="7" fill="{accent}"/>'''
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 256 300" width="512" height="600">
<defs>
<linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3A4660"/><stop offset="1" stop-color="#1B2335"/></linearGradient>
<linearGradient id="u" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2E3A52"/><stop offset="1" stop-color="#1A2233"/></linearGradient>
<linearGradient id="a" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{accent}"/><stop offset="1" stop-color="{accent}" stop-opacity="0.6"/></linearGradient>
</defs>
<ellipse cx="128" cy="288" rx="104" ry="10" fill="#0B1220" fill-opacity="0.18"/>
<rect x="20" y="16" width="216" height="266" rx="24" fill="url(#b)"/>
<rect x="20" y="16" width="216" height="10" rx="5" fill="url(#a)"/>
<rect x="22" y="18" width="212" height="262" rx="22" fill="none" stroke="#FFFFFF" stroke-opacity="0.12" stroke-width="3"/>
{units}
</svg>'''
for name,acc in [("server","#3B82F6"),("server_purple","#8B5CF6"),("server_green","#22C55E")]:
    cairosvg.svg2png(bytestring=svg(acc).encode(),write_to=name+".png")
