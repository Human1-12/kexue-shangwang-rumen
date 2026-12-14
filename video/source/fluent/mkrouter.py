import cairosvg
s='''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 220" width="600" height="440">
<defs><linearGradient id="b" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#DDE3EE"/></linearGradient>
<linearGradient id="f" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3A4660"/><stop offset="1" stop-color="#1B2335"/></linearGradient></defs>
<ellipse cx="150" cy="208" rx="130" ry="9" fill="#0B1220" fill-opacity="0.16"/>
<rect x="60" y="14" width="12" height="110" rx="6" fill="url(#f)" transform="rotate(-12 66 124)"/>
<rect x="228" y="14" width="12" height="110" rx="6" fill="url(#f)" transform="rotate(12 234 124)"/>
<rect x="22" y="110" width="256" height="90" rx="22" fill="url(#b)" stroke="#B8C2D4" stroke-width="3"/>
<rect x="22" y="170" width="256" height="30" rx="15" fill="#C9D2E2" fill-opacity="0.6"/>
<circle cx="70" cy="150" r="9" fill="#34D399"/><circle cx="70" cy="150" r="15" fill="#34D399" fill-opacity="0.25"/>
<circle cx="105" cy="150" r="9" fill="#3B82F6"/><circle cx="140" cy="150" r="9" fill="#3B82F6"/><circle cx="175" cy="150" r="9" fill="#F59E0B"/>
<rect x="200" y="142" width="50" height="16" rx="8" fill="#8A96AD"/>
</svg>'''
cairosvg.svg2png(bytestring=s.encode(),write_to='router_box.png')
