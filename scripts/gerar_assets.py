# -*- coding: utf-8 -*-
"""
gerar_assets.py — Gera os SVGs decorativos do README (Frutiger Aero + Windows 7 + MSN + colagem).

▸ Os SVGs são SÓ moldura/decoração. Todo o texto do README é Markdown/HTML real
  (selecionável e legível por IAs, buscadores e leitores de tela).
▸ Os ícones de ferramentas viram "orbs" brilhantes. O ícone original é baixado
  e embutido em base64 dentro do SVG, porque o GitHub bloqueia imagens externas
  dentro de SVG. Por isso este script precisa de internet.

Uso (na raiz do repositório):
    python scripts/gerar_assets.py            # gera tudo
    python scripts/gerar_assets.py --sem-icones  # só molduras (sem baixar ícones)

Somente biblioteca padrão do Python 3.8+ (nenhum pip install).
"""
import base64, html, random, sys, urllib.request
from pathlib import Path

# ───────────── Paleta ─────────────
IND, LAV, PLA, STR, FLG = "#2B2D42", "#8D99AE", "#EDF2F4", "#EF233C", "#D90429"
FONT = "'Segoe UI', Tahoma, 'Helvetica Neue', Arial, sans-serif"

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
ICON_OUT = OUT / "icons"

# ───────────── Ícones (nome do arquivo, URL, categoria) ─────────────
ICONS = [
    # Microsoft & Power Platform → orb lavanda
    ("power-bi",       "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-BI.svg", "ms"),
    ("power-automate", "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-Automate-Colored.svg", "ms"),
    ("power-apps",     "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-Apps-Colored.svg", "ms"),
    ("dataverse",      "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Dataverse-Colored.svg", "ms"),
    ("power-query",    "https://cdn.jsdelivr.net/gh/microsoft/PowerBI-Icons@main/SVG/Power-Query-Colored.svg", "ms"),
    ("dynamics-365",   "https://cdn.jsdelivr.net/gh/DamoBird365/microsoft-cloud-icons@master/icons/dynamics-365/dynamics-365.svg", "ms"),
    ("excel",          "https://cdn.jsdelivr.net/gh/DamoBird365/microsoft-cloud-icons@master/icons/microsoft-365/excel.svg", "ms"),
    ("azure",          "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/azure/azure-original.svg", "ms"),
    # Dados & Bancos → orb morango
    ("knime",          "https://cdn.simpleicons.org/knime/FDD500", "data"),
    ("python",         "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg", "data"),
    ("pandas",         "https://cdn.simpleicons.org/pandas/150458", "data"),
    ("r",              "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/r/r-original.svg", "data"),
    ("postgresql",     "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/postgresql/postgresql-original.svg", "data"),
    ("mysql",          "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/mysql/mysql-original.svg", "data"),
    ("sql-server",     "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/microsoftsqlserver/microsoftsqlserver-plain.svg", "data"),
    # Produtividade & Criação → orb indigo
    ("git",            "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg", "prod"),
    ("vscode",         "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original.svg", "prod"),
    ("powershell",     "https://cdn.jsdelivr.net/gh/devicons/devicon/icons/powershell/powershell-original.svg", "prod"),
    ("trello",         "https://cdn.simpleicons.org/trello/0052CC", "prod"),
    ("gimp",           "https://cdn.simpleicons.org/gimp/5C5543", "prod"),
    ("premiere-pro",   "https://skillicons.dev/icons?i=pr", "prod"),
    ("discord",        "https://cdn.simpleicons.org/discord/5865F2", "prod"),
]
# cor da borda do orb por categoria (o centro é sempre Platinum → ícone sempre legível)
TINT = {"ms": ("#B7C0CF", LAV, "#5E6880"), "data": ("#F7A3AD", STR, FLG), "prod": ("#8D93AE", "#4A4E6A", IND)}

esc = lambda s: html.escape(s, quote=True)

# ═════════════ ORB (tutoriais Frutiger Aero) ═════════════
def orb_svg(slug, data_uri, cat, label):
    """
    Camadas (de baixo p/ cima), seguindo os tutoriais anexados:
      7. glow externo da cor base         5. sombra oval abaixo
      1/2. círculo com gradiente radial (escuro na borda → claro no centro-baixo)
      3. vinheta clara na borda           6. brilho saturado embaixo
      ícone                               4. reflexo superior (elipse branca com gradiente)
    """
    light, base, dark = TINT[cat]
    u = slug.replace("-", "")
    icon = f'<image href="{data_uri}" x="27" y="25" width="42" height="42" preserveAspectRatio="xMidYMid meet"/>' if data_uri else ""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="96" height="96" viewBox="0 0 96 96" role="img" aria-label="{esc(label)}">
<title>{esc(label)}</title>
<defs>
  <radialGradient id="b{u}" cx=".5" cy=".68" r=".62">
    <stop offset="0" stop-color="#FFFFFF"/><stop offset=".38" stop-color="{PLA}"/>
    <stop offset=".72" stop-color="{light}"/><stop offset=".9" stop-color="{base}"/><stop offset="1" stop-color="{dark}"/>
  </radialGradient>
  <linearGradient id="r{u}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".55" stop-color="#fff" stop-opacity=".35"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <linearGradient id="k{u}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#fff" stop-opacity=".9"/><stop offset=".5" stop-color="#fff" stop-opacity=".1"/><stop offset="1" stop-color="#fff" stop-opacity=".6"/>
  </linearGradient>
  <filter id="g{u}" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="3.5"/></filter>
  <filter id="s{u}" x="-50%" y="-200%" width="200%" height="500%"><feGaussianBlur stdDeviation="2.5"/></filter>
  <filter id="w{u}" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5"/></filter>
  <clipPath id="c{u}"><circle cx="48" cy="45" r="37"/></clipPath>
</defs>
<circle cx="48" cy="45" r="40" fill="{base}" opacity=".45" filter="url(#g{u})"/>
<ellipse cx="48" cy="88" rx="26" ry="4.5" fill="{IND}" opacity=".45" filter="url(#s{u})"/>
<circle cx="48" cy="45" r="37" fill="url(#b{u})"/>
<circle cx="48" cy="45" r="35.5" fill="none" stroke="#fff" stroke-opacity=".35" stroke-width="3"/>
<ellipse cx="48" cy="70" rx="24" ry="12" fill="{base}" opacity=".35" filter="url(#w{u})" clip-path="url(#c{u})"/>
{icon}
<ellipse cx="48" cy="25" rx="26" ry="16" fill="url(#r{u})" opacity=".85"/>
<circle cx="48" cy="45" r="37" fill="none" stroke="url(#k{u})" stroke-width="1.2"/>
<circle cx="48" cy="45" r="37.6" fill="none" stroke="{dark}" stroke-opacity=".55" stroke-width=".8"/>
</svg>'''

def fetch_data_uri(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (readme-assets)"})
    with urllib.request.urlopen(req, timeout=20) as r:
        data = r.read(); ctype = (r.headers.get("Content-Type") or "").lower()
    if b"<svg" in data[:800] or "svg" in ctype: mime = "image/svg+xml"
    elif data[:8] == b"\x89PNG\r\n\x1a\n": mime = "image/png"
    else: mime = ctype.split(";")[0] or "image/png"
    return f"data:{mime};base64," + base64.b64encode(data).decode()

# ═════════════ Peças compartilhadas (papel rasgado, fita, vidro) ═════════════
def defs(u):
    return f'''<defs>
  <filter id="paper{u}" x="-6%" y="-20%" width="112%" height="150%">
    <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="3" seed="7" result="n"/>
    <feColorMatrix in="n" type="matrix" values=".33 .33 .33 0 0 .33 .33 .33 0 0 .33 .33 .33 0 0 0 0 0 0 1" result="g"/>
    <feComponentTransfer in="g" result="s"><feFuncR type="linear" slope=".14" intercept=".86"/><feFuncG type="linear" slope=".14" intercept=".86"/><feFuncB type="linear" slope=".14" intercept=".86"/></feComponentTransfer>
    <feBlend in="SourceGraphic" in2="s" mode="multiply" result="t"/><feComposite in="t" in2="SourceAlpha" operator="in" result="p"/>
    <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="b"/><feOffset in="b" dx="1" dy="3" result="o"/>
    <feFlood flood-color="{IND}" flood-opacity=".45"/><feComposite in2="o" operator="in" result="sh"/>
    <feMerge><feMergeNode in="sh"/><feMergeNode in="p"/></feMerge>
  </filter>
  <filter id="shadow{u}" x="-5%" y="-10%" width="110%" height="130%">
    <feGaussianBlur in="SourceAlpha" stdDeviation="5"/><feOffset dy="4" result="o"/>
    <feFlood flood-color="#000" flood-opacity=".35"/><feComposite in2="o" operator="in" result="sh"/>
    <feMerge><feMergeNode in="sh"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <linearGradient id="glass{u}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#9AA5B8"/><stop offset=".48" stop-color="{LAV}"/><stop offset=".52" stop-color="#5E6680"/><stop offset="1" stop-color="{IND}"/>
  </linearGradient>
  <linearGradient id="body{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{IND}"/><stop offset="1" stop-color="#1E1F2E"/></linearGradient>
  <linearGradient id="red{u}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#F7606F"/><stop offset=".5" stop-color="{STR}"/><stop offset=".51" stop-color="{FLG}"/><stop offset="1" stop-color="#B00322"/>
  </linearGradient>
  <linearGradient id="btn{u}" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#C9D1DC"/><stop offset=".5" stop-color="{LAV}"/><stop offset=".51" stop-color="#6F7A90"/><stop offset="1" stop-color="#4A5068"/>
  </linearGradient>
  <linearGradient id="shine{u}" x1="0" y1="0" x2="1" y2="0">
    <stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".45"/><stop offset="1" stop-color="#fff" stop-opacity="0"/>
  </linearGradient>
  <radialGradient id="bubble{u}" cx=".35" cy=".3" r=".7">
    <stop offset="0" stop-color="#fff" stop-opacity=".95"/><stop offset=".35" stop-color="{PLA}" stop-opacity=".35"/>
    <stop offset=".85" stop-color="{LAV}" stop-opacity=".25"/><stop offset="1" stop-color="{PLA}" stop-opacity=".8"/>
  </radialGradient>
  <pattern id="dots{u}" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="{IND}" opacity=".18"/></pattern>
  <pattern id="lines{u}" width="24" height="24" patternUnits="userSpaceOnUse"><path d="M0 23.5H24" stroke="{LAV}" opacity=".35"/></pattern>
</defs>'''

def torn(x, y, w, h, sides="tb", amp=4, seed=1):
    """Retângulo com bordas rasgadas nos lados indicados (t, r, b, l)."""
    r = random.Random(seed)
    def edge(p0, p1, rough):
        (ax, ay), (bx, by) = p0, p1
        L = max(abs(bx-ax), abs(by-ay)); pts = []; t = 0
        while t < L:
            f = t / L; px, py = ax+(bx-ax)*f, ay+(by-ay)*f
            if rough:
                d = r.uniform(-amp, amp)
                if ay == by: py += d
                else: px += d
            pts.append((px, py)); t += r.uniform(5, 13) if rough else L
        return pts
    tl, tr, br, bl = (x, y), (x+w, y), (x+w, y+h), (x, y+h)
    pts = edge(tl, tr, 't' in sides) + edge(tr, br, 'r' in sides) + edge(br, bl, 'b' in sides) + edge(bl, tl, 'l' in sides)
    return "M" + " L".join(f"{a:.1f},{b:.1f}" for a, b in pts) + " Z"

def tape(cx, cy, w=70, h=20, rot=-8, color=STR, op=.8, seed=3):
    p = torn(-w/2, -h/2, w, h, "lr", amp=2.5, seed=seed)
    return (f'<g transform="translate({cx},{cy}) rotate({rot})"><path d="{p}" fill="{color}" opacity="{op}"/>'
            f'<path d="M{-w/2+3},{-h/2+4} H{w/2-3}" stroke="#fff" stroke-opacity=".35" stroke-width="2"/></g>')

def win_buttons(xr, y, u, h=20):
    cw, mw = 44, 27; xc = xr-cw; xm = xc-mw; xn = xm-mw
    return f'''<rect x="{xn}" y="{y}" width="{mw}" height="{h}" rx="4" fill="url(#btn{u})" stroke="{IND}" stroke-opacity=".6"/>
<rect x="{xn+9}" y="{y+13}" width="9" height="3" fill="{PLA}"/>
<rect x="{xm}" y="{y}" width="{mw}" height="{h}" rx="4" fill="url(#btn{u})" stroke="{IND}" stroke-opacity=".6"/>
<rect x="{xm+8}" y="{y+5}" width="11" height="9" fill="none" stroke="{PLA}" stroke-width="2"/>
<rect x="{xc}" y="{y}" width="{cw}" height="{h}" rx="4" fill="url(#red{u})" stroke="#7A0015" stroke-opacity=".7"/>
<path d="M{xc+17},{y+5} l10,10 M{xc+27},{y+5} l-10,10" stroke="{PLA}" stroke-width="2.4" stroke-linecap="round"/>'''

def titlebar(x, y, w, u, h=32, r=10):
    """Barra de título Aero SEM texto (o título real fica no Markdown)."""
    return f'''<clipPath id="tb{u}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/></clipPath>
<rect x="{x}" y="{y}" width="{w}" height="{h+r}" rx="{r}" fill="url(#glass{u})" clip-path="url(#tb{u})"/>
<rect x="{x+2}" y="{y+2}" width="{w-4}" height="{h/2-2}" rx="{r-2}" fill="#fff" opacity=".18"/>
<rect x="{x-160}" y="{y}" width="160" height="{h}" fill="url(#shine{u})" clip-path="url(#tb{u})">
  <animate attributeName="x" values="{x-160};{x+w};{x+w}" keyTimes="0;.35;1" dur="7s" repeatCount="indefinite"/></rect>
<circle cx="{x+20}" cy="{y+h/2}" r="8" fill="url(#red{u})" stroke="{PLA}" stroke-width="1.5"/>
<circle cx="{x+17}" cy="{y+h/2-3}" r="2.5" fill="#fff" opacity=".7"/>
{win_buttons(x+w-8, y+6, u)}'''

def svg(w, h, body, u):
    # aria-hidden: tudo aqui é decorativo; o conteúdo está no Markdown
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" aria-hidden="true">'
            f'{defs(u)}{body}</svg>')

def star(x, y, s=1, c=STR):
    return (f'<path transform="translate({x} {y}) scale({s})" d="M0,-12 C2,-3 3,-2 12,0 C3,2 2,3 0,12 C-2,3 -3,2 -12,0 C-3,-2 -2,-3 0,-12Z" fill="{c}">'
            f'<animate attributeName="opacity" values="1;.3;1" dur="3s" repeatCount="indefinite"/></path>')

def bubble(cx, cy, r, u, d=0):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#bubble{u})" stroke="#fff" stroke-opacity=".7">'
            f'<animateTransform attributeName="transform" type="translate" values="0 0;0 -6;0 0" dur="5s" begin="{d}s" repeatCount="indefinite"/></circle>')

# ═════════════ HERO (colagem decorativa, sem texto) ═════════════
def hero():
    u = "h"; b = []
    base = torn(10, 14, 880, 232, "tblr", 4, 11)
    b += [f'<path d="{base}" fill="{LAV}" filter="url(#paper{u})"/>', f'<path d="{base}" fill="url(#dots{u})"/>',
          f'<path d="{torn(600, 22, 270, 110, "tblr", 5, 21)}" fill="{PLA}" opacity=".55" transform="rotate(4 735 77)"/>',
          f'<path d="{torn(24, 160, 220, 80, "tblr", 5, 22)}" fill="{IND}" opacity=".25" transform="rotate(-5 134 200)"/>']
    for a in [(860, 215, 24, 0), (40, 52, 16, 1.2), (575, 26, 11, .6), (885, 150, 13, 2), (300, 228, 10, 1.6)]:
        b.append(bubble(*a[:3], u, a[3]))
    # janela "Messenger" (contatos)
    x, y, w, h = 52, 34, 560, 186
    b.append(f'<g filter="url(#shadow{u})"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="url(#body{u})" stroke="{PLA}" stroke-opacity=".55"/></g>')
    b.append(titlebar(x, y, w, u))
    ax, ay = x+24, y+50
    b += [f'<rect x="{ax-4}" y="{ay-4}" width="112" height="112" rx="16" fill="url(#btn{u})" stroke="{PLA}" stroke-width="1.5"/>',
          f'<rect x="{ax+4}" y="{ay+4}" width="96" height="96" rx="10" fill="url(#red{u})"/>',
          # silhueta do "boneco" do Messenger
          f'<circle cx="{ax+52}" cy="{ay+40}" r="17" fill="{PLA}" opacity=".95"/>',
          f'<path d="M{ax+22},{ay+96} C{ax+22},{ay+66} {ax+82},{ay+66} {ax+82},{ay+96} Z" fill="{PLA}" opacity=".95"/>',
          f'<rect x="{ax+6}" y="{ay+6}" width="92" height="40" rx="9" fill="#fff" opacity=".18"/>']
    tx = x+150
    # "linhas" de texto abstratas (placeholder visual — o texto real está no README)
    b += [f'<rect x="{tx}" y="{y+58}" width="240" height="16" rx="8" fill="{PLA}" opacity=".9"/>',
          f'<circle cx="{tx+7}" cy="{y+93}" r="6" fill="{STR}" stroke="{PLA}" stroke-width="1.5"><animate attributeName="opacity" values="1;.45;1" dur="2s" repeatCount="indefinite"/></circle>',
          f'<rect x="{tx+20}" y="{y+88}" width="190" height="10" rx="5" fill="{LAV}"/>',
          f'<rect x="{tx}" y="{y+112}" width="380" height="30" rx="6" fill="{PLA}" opacity=".1" stroke="{LAV}" stroke-opacity=".5"/>',
          f'<rect x="{tx+12}" y="{y+123}" width="260" height="8" rx="4" fill="{LAV}" opacity=".8"/>',
          f'<path d="M{x+1},{y+h-22} H{x+w-1}" stroke="{LAV}" stroke-opacity=".35"/>',
          f'<circle cx="{x+18}" cy="{y+h-11}" r="4" fill="{STR}"/><rect x="{x+28}" y="{y+h-14}" width="110" height="6" rx="3" fill="{LAV}" opacity=".6"/>']
    # polaroid com mini-gráfico
    pc = [f'<path d="{torn(0, 0, 196, 200, "tblr", 3, 31)}" fill="{PLA}" filter="url(#paper{u})"/>',
          f'<rect x="14" y="14" width="168" height="140" fill="{IND}"/><rect x="14" y="14" width="168" height="140" fill="url(#lines{u})"/>']
    for i, (bx, bh) in enumerate([(34, 70), (64, 48), (94, 92), (124, 62), (154, 112)]):
        pc.append(f'<rect x="{bx}" y="{142-bh}" width="18" height="{bh}" rx="3" fill="{STR if i == 4 else LAV}">'
                  f'<animate attributeName="height" values="0;{bh}" dur=".9s" begin="{i*.15}s" fill="freeze"/>'
                  f'<animate attributeName="y" values="142;{142-bh}" dur=".9s" begin="{i*.15}s" fill="freeze"/></rect>')
    pc += [f'<polyline points="43,64 73,86 103,44 133,74 163,26" fill="none" stroke="{PLA}" stroke-width="2.5" stroke-linejoin="round"/>',
           f'<circle cx="163" cy="26" r="4" fill="{PLA}"/>', star(98, 178, .9, STR)]
    b.append(f'<g transform="translate(664 30) rotate(5 98 100)">{"".join(pc)}</g>')
    b += [tape(762, 34, 84, 22, -6, LAV, .85, 41), tape(62, 38, 72, 20, -35, PLA, .7, 63),
          tape(608, 214, 64, 20, -30, STR, .8, 62), star(640, 236), star(300, 26, .8), star(876, 86, .7)]
    return svg(900, 260, "".join(b), u)

# ═════════════ Moldura de janela: topo / base (o conteúdo real fica no meio) ═════════════
def win_top(kind, seed):
    """kind = 'msn' (conversa) | 'explorer' (pasta)."""
    u = "t" + kind[:2] + str(seed); b = []
    b.append(f'<path d="{torn(6, 4, 888, 84, "tlr", 3.5, seed)}" fill="{LAV}" filter="url(#paper{u})"/>')
    b.append(f'<path d="{torn(6, 4, 888, 84, "tlr", 3.5, seed)}" fill="url(#dots{u})"/>')
    b.append(titlebar(20, 14, 860, u))
    b.append(f'<rect x="20" y="46" width="860" height="38" fill="{IND}"/>')
    if kind == "explorer":
        b += [f'<circle cx="40" cy="65" r="10" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><path d="M43,60 l-5,5 l5,5" fill="none" stroke="{PLA}" stroke-width="2"/>',
              f'<circle cx="64" cy="65" r="10" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><path d="M61,60 l5,5 l-5,5" fill="none" stroke="{PLA}" stroke-width="2"/>',
              f'<rect x="84" y="53" width="620" height="24" rx="4" fill="{PLA}" stroke="{LAV}"/>',
              f'<path d="M96,59 h8 l2,3 h10 v9 h-20z" fill="{STR}"/>',
              f'<rect x="714" y="53" width="156" height="24" rx="4" fill="{PLA}" stroke="{LAV}"/>',
              f'<circle cx="853" cy="64" r="5" fill="none" stroke="{IND}" stroke-width="1.6"/><path d="M857,68 l4,4" stroke="{IND}" stroke-width="1.8"/>']
    else:  # barra de ferramentas do MSN: emoticons, nudge, etc.
        for i, c in enumerate([STR, LAV, PLA, LAV]):
            cx = 44 + i*34
            b.append(f'<circle cx="{cx}" cy="65" r="11" fill="url(#btn{u})" stroke="{PLA}" stroke-opacity=".6"/><circle cx="{cx}" cy="65" r="5" fill="{c}"/>')
        b.append(f'<circle cx="850" cy="65" r="6" fill="{STR}"><animate attributeName="opacity" values="1;.35;1" dur="1.6s" repeatCount="indefinite"/></circle>')
    b.append(tape(860, 12, 70, 20, 28, STR, .8, seed+5))
    return svg(900, 92, "".join(b), u)

def win_bottom(kind, seed):
    u = "b" + kind[:2] + str(seed); b = []
    b.append(f'<path d="{torn(6, 2, 888, 60, "blr", 3.5, seed)}" fill="{LAV}" filter="url(#paper{u})"/>')
    b.append(f'<path d="{torn(6, 2, 888, 60, "blr", 3.5, seed)}" fill="url(#dots{u})"/>')
    if kind == "msn":   # caixa de digitação + botão Enviar
        b += [f'<path d="M20,6 H880 V40 Q880,48 872,48 H28 Q20,48 20,40 Z" fill="{IND}"/>',
              f'<rect x="32" y="13" width="720" height="28" rx="5" fill="{PLA}" stroke="{LAV}"/>',
              f'<rect x="42" y="20" width="1.6" height="14" fill="{IND}"><animate attributeName="opacity" values="1;0;1" dur="1s" repeatCount="indefinite"/></rect>',
              f'<rect x="764" y="13" width="104" height="28" rx="5" fill="url(#red{u})" stroke="#7A0015" stroke-opacity=".6"/>',
              f'<rect x="766" y="15" width="100" height="11" rx="4" fill="#fff" opacity=".25"/>',
              f'<path d="M806,20 l16,7 l-16,7 l3,-7z" fill="{PLA}"/>']
    else:               # barra de status
        b += [f'<path d="M20,6 H880 V30 Q880,38 872,38 H28 Q20,38 20,30 Z" fill="{IND}"/>',
              f'<rect x="34" y="18" width="120" height="6" rx="3" fill="{LAV}" opacity=".7"/>',
              f'<g transform="translate(846 14)"><rect width="16" height="16" rx="3" fill="url(#red{u})"/><rect x="2" y="2" width="12" height="6" rx="2" fill="#fff" opacity=".3"/></g>']
    b.append(tape(46, 56, 66, 18, -12, PLA, .75, seed+3))
    return svg(900, 70, "".join(b), u)

def divider():
    u = "d"; b = [f'<path d="{torn(0, 10, 900, 18, "tb", 4, 91)}" fill="{LAV}" filter="url(#paper{u})"/>',
                  f'<path d="{torn(120, 20, 660, 8, "tb", 2.5, 92)}" fill="{STR}"/>',
                  f'<path d="{torn(0, 10, 900, 18, "tb", 4, 91)}" fill="url(#dots{u})"/>']
    b += [f'<circle cx="{cx}" cy="19" r="7" fill="url(#bubble{u})" stroke="#fff" stroke-opacity=".8"/>' for cx in (60, 450, 840)]
    return svg(900, 40, "".join(b), u)

def tape_icon(color, seed):
    """Pedaço de fita que antecede os títulos de categoria (texto do título é real)."""
    u = "f" + str(seed)
    return svg(60, 24, tape(30, 12, 52, 16, -8, color, .9, seed), u)

def footer():
    u = "ft"; b = []
    b.append(f'<path d="{torn(0, 4, 900, 30, "t", 6, 101)}" fill="{LAV}" filter="url(#paper{u})"/>')
    b.append(f'<path d="{torn(0, 4, 900, 30, "t", 6, 101)}" fill="url(#dots{u})"/>')
    b += [f'<rect x="0" y="28" width="900" height="50" rx="8" fill="url(#glass{u})"/>',
          f'<rect x="2" y="30" width="896" height="20" rx="7" fill="#fff" opacity=".15"/>',
          f'<circle cx="34" cy="53" r="20" fill="url(#red{u})" stroke="{PLA}" stroke-width="1.5"/>',
          f'<ellipse cx="34" cy="44" rx="13" ry="8" fill="#fff" opacity=".35"/>', star(34, 54, .75, PLA)]
    icons = [f'<rect x="-8" y="0" width="4" height="8" fill="{PLA}"/><rect x="-2" y="-6" width="4" height="14" fill="{PLA}"/><rect x="4" y="-3" width="4" height="11" fill="{STR}"/>',
             f'<rect x="-9" y="-7" width="18" height="12" rx="3" fill="{PLA}"/><path d="M-4,5 l-2,5 l6,-5z" fill="{PLA}"/>',
             f'<path d="M-10,-6 h7 l2,3 h11 v12 h-20z" fill="{PLA}"/><rect x="-10" y="-1" width="20" height="10" fill="{LAV}"/>',
             f'<rect x="-9" y="-8" width="18" height="16" rx="2" fill="none" stroke="{PLA}" stroke-width="2"/><path d="M-5,-2 l4,3 l-4,3" stroke="{PLA}" stroke-width="2" fill="none"/>']
    for i, ic in enumerate(icons):
        bx = 74 + i*56; act = i == 1
        b.append(f'<rect x="{bx}" y="34" width="48" height="38" rx="5" fill="{"#fff" if act else IND}" opacity="{.22 if act else .45}" stroke="{PLA}" stroke-opacity=".4"/><g transform="translate({bx+24} 54)">{ic}</g>')
    b += [f'<path d="M780,36 V70" stroke="{PLA}" stroke-opacity=".3"/>',
          f'<circle cx="800" cy="53" r="5" fill="{STR}"><animate attributeName="opacity" values="1;.4;1" dur="2s" repeatCount="indefinite"/></circle>',
          f'<rect x="818" y="45" width="60" height="6" rx="3" fill="{PLA}" opacity=".8"/><rect x="830" y="56" width="48" height="6" rx="3" fill="{PLA}" opacity=".5"/>']
    return svg(900, 82, "".join(b), u)

# ═════════════ Execução ═════════════
def main():
    OUT.mkdir(exist_ok=True); ICON_OUT.mkdir(exist_ok=True)
    files = {"hero.svg": hero(), "divider.svg": divider(), "footer.svg": footer(),
             "msn-top.svg": win_top("msn", 111), "msn-bottom.svg": win_bottom("msn", 121),
             "explorer-top.svg": win_top("explorer", 131), "explorer-bottom.svg": win_bottom("explorer", 141),
             "tape-indigo.svg": tape_icon(IND, 151), "tape-red.svg": tape_icon(STR, 161), "tape-lavender.svg": tape_icon(LAV, 171)}
    for n, c in files.items():
        (OUT / n).write_text(c, encoding="utf-8")
    print(f"✔ {len(files)} molduras geradas em {OUT}")

    if "--sem-icones" in sys.argv:
        return
    ok = 0
    for slug, url, cat in ICONS:
        try:
            uri = fetch_data_uri(url); ok += 1; status = "✔"
        except Exception as e:  # sem internet / URL fora do ar → orb vazio, README não quebra
            uri, status = None, f"✘ ({e.__class__.__name__}) — orb gerado sem ícone"
        (ICON_OUT / f"{slug}.svg").write_text(orb_svg(slug, uri, cat, slug), encoding="utf-8")
        print(f"  {status} {slug}")
    print(f"✔ {ok}/{len(ICONS)} orbs com ícone em {ICON_OUT}")

if __name__ == "__main__":
    main()
