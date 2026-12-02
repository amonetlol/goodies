#!/usr/bin/env python3
"""gerar-paletas.py — atualiza o catálogo de paletas reutilizáveis em outros rices.

As paletas do Mango já ficam no formato do catálogo e são a fonte para o índice.

Saída:
  palettes/<rice>/<slug>.json  — uma paleta por arquivo (formato abaixo)
  index.json                   — lista de tudo (paleta → rice, GTK, ícones, zips disponíveis)
Formato de cada paleta:
  nome, slug, rice, origem, esquema (dark|light), gtk, icones, cursor,
  ui: {bg, bg2, fg, accent, accent2, urgent, ...extras do rice},
  ansi: [16 cores: 0–7 normais, 8–15 brilhantes],
  gtk_zip / icones_zip: zip em gtk/ ou icons/ quando o tema é sob medida (senão null = tema do upstream)
"""
import json, re
from pathlib import Path

C = Path(__file__).resolve().parent.parent          # ORCA/Cachy
P = Path(__file__).resolve().parent                 # ORCA/Cachy/palette
UI = ('bg', 'bg2', 'bg3', 'fg', 'muted', 'accent', 'accent2', 'urgent', 'orange')


def slug(s): return re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')


def zip_de(pasta, nome):
    if not nome:
        return None
    if nome.startswith('ORCA-') and '-void-' in nome:
        z = P / pasta / 'awesome-void-pc.zip'
        if z.exists():
            return f'{pasta}/{z.name}'
    if nome in {'Colloid-DraculaBlueAwesome-Dark', 'Colloid-DraculaCyan-Dark', 'Colloid-DraculaGreen-Dark'}:
        z = P / pasta / 'awesome-dracula-void.zip'
        if z.exists():
            return f'{pasta}/{z.name}'
    z = P / pasta / f'{nome}.zip'
    if z.exists():
        return f'{pasta}/{z.name}'
    for z in (P / pasta).glob('*.zip'):           # pacotes com variantes (ex.: Tela-circle-brown → -light/-dark)
        if nome.startswith(z.stem):
            return f'{pasta}/{z.name}'
    return None


def de_json(rice, f):
    d = json.loads(f.read_text())
    ui = {k: d[k] for k in UI if k in d}
    return dict(nome=d['nome'], slug=f.stem, rice=rice, origem=d.get('fonte', f'Gogh: {d["nome"]}'),
                esquema=d.get('esquema', 'dark'), gtk=d.get('gtk'), icones=d.get('icones'), cursor='Vimix-cursors',
                ui=ui, ansi=d.get('cores', []))


def de_kitty(rice, nome, kitty, gtk, icones, extras, *, terminal=False):
    texto = kitty.read_text()
    k = dict(re.findall(r'(?m)^(\w+)\s+(#[0-9A-Fa-f]{6})', texto))
    ansi = [k[f'color{i}'].upper() for i in range(16)]
    ui = dict(bg=k['background'].upper(), fg=k['foreground'].upper(), accent=k['active_border_color'].upper(),
              bg2=k['inactive_border_color'].upper(), **extras)
    paleta = dict(nome=nome, slug=slug(nome), rice=rice, origem=f'Gogh: {nome}', esquema='dark', gtk=gtk, icones=icones,
                  cursor='Vimix-cursors', ui=ui, ansi=ansi)
    if terminal:
        paleta['terminal'] = dict(
            bg=k['background'].upper(), fg=k['foreground'].upper(), cursor=k['cursor'].upper(),
            cursor_fg=k['background'].upper() if re.search(r'(?m)^cursor_text_color\s+background$', texto)
            else k['cursor_text_color'].upper(),
            selecao_bg=k['selection_background'].upper(), selecao_fg=k['selection_foreground'].upper())
    return paleta


pal = []
for f in sorted((C / 'distro/void-pc/awesome/temas').glob('*.json')):
    d = json.loads(f.read_text())
    c = d['colors']
    pal.append(dict(nome=d['name'], slug=slug(d['name']), rice='awesome-void-pc',
                    origem='Awesome Void PC', esquema=d.get('mode', 'dark'),
                    gtk=d['gtk'], icones=d['icons'], cursor='Vimix-cursors',
                    ui=dict(bg=c['bg'], bg2=c['bg_alt'], fg=c['fg'], accent=c['accent'],
                            accent2=c['accent2'], urgent=c['red']), ansi=d['kitty']['ansi'],
                    starship_template='starship/awesome-void-pc.toml'))
for f in sorted((C / 'i3/home/.config/i3/themes').glob('*.json')):
    pal.append(de_json('i3', f))
for f in sorted((C / 'niri/home/.config/niri/themes').glob('*.json')):
    pal.append(de_json('niri', f))
pal.append(de_kitty('dwm-cachyos', 'Traffic', C / 'distro/cachyos/dwm/home/.config/dwm/kitty-theme.conf',
                    'Gruvbox-Dark-Medium', 'Gruvbox-Plus-Dark-Traffic', {'accent2': '#8A5249', 'urgent': '#8A5249'}))
pal.append(de_kitty('dwm-opensuse', 'Base2Tone Lake', C / 'distro/opensuse/dwm/home/.config/dwm/kitty-theme.conf',
                    'Colloid-Base2ToneLake-Dark', 'MacTahoe-dark', {'urgent': '#3E91AC'}))
pal.append(de_kitty('dwm-debian', 'Pastel Ega', C / 'distro/debian/dwm/home/.config/dwm/kitty-theme.conf',
                    'Colloid-PastelEga-Dark', 'Colloid-PastelEga-Dark', {'urgent': '#DD4274'}))
pal.append(de_kitty('dwm-gentoo', 'Brushtrees Dark', C / 'distro/gentoo/dwm/home/.config/dwm/kitty-theme.conf',
                    'Colloid-Brushtrees-Dark', 'Colloid-Teal-Nord-Dark', {'urgent': '#B38686'}))
pal.append(de_kitty('xmonad-cachyos', 'Juicy', C / 'distro/cachyos/xmonad/home/.config/xmonad/kitty-theme.conf',
                    'Colloid-Juicy-Dark', 'Colloid-Teal-Dark',
                    {'ativo': '#FF0945', 'urgent': '#FFF64A', 'muted': '#555753', 'borda': '#2E3436', 'accent2': '#FF0945'}))
pal.append(de_kitty('xmonad-opensuse', 'Eva Dim', C / 'distro/opensuse/xmonad/home/.config/xmonad/kitty-theme.conf',
                    'Colloid-EvaDim-Dark', 'Colloid-EvaDim-Dark', {'urgent': '#C4676C'}))
pal.append(de_kitty('xmonad-debian', 'Monokai Pro Octagon', C / 'distro/debian/xmonad/home/.config/xmonad/kitty-theme.conf',
                    'Colloid-MonokaiProOctagon-Dark', 'Colloid-MonokaiProOctagon-Dark', {'urgent': '#FF657A'}))
pal.append(de_kitty('xmonad-fedora', 'Palenight', C / 'distro/fedora/xmonad/home/.config/xmonad/kitty-theme.conf',
                    'Colloid-Palenight-Dark', 'Colloid-Palenight-Dark', {'urgent': '#F07178'}))
pal.append(de_kitty('dwm-nixos', 'Lunaria Dark', C / 'distro/nixos/dwm/home/.config/dwm/kitty-theme.conf',
                    'Colloid-LunariaDark-Dark', 'Colloid-LunariaDark-Dark', {'urgent': '#846560'}))
pal.append(de_kitty('dwm-slackware', 'Sandstone Warm', C / 'distro/slackware/dwm/home/.config/dwm/kitty-theme.conf',
                    'Colloid-SandstoneWarm-Light', 'Colloid-SandstoneWarm-Light', {'urgent': '#CF2522'}))
pal.append(de_kitty('dwm-alpine', 'Seoulbones Dark', C / 'distro/alpine/dwm/home/.config/dwm/kitty-theme.conf',
                    'Colloid-Seoulbones-Dark', 'Colloid-Seoulbones-Dark', {'urgent': '#E388A3'}))
solus = de_kitty('dwm-solus', 'Lunaria Eclipse', C / 'distro/solus/dwm/home/.config/dwm/kitty-theme.conf',
                 'Colloid-Dark-Nord', 'Colloid-Nord-Dark', {'urgent': '#BA9088'}, terminal=True)
solus['icones_base'] = 'Breeze'
solus['starship_template'] = 'starship/dwm-solus-lunaria-eclipse.toml'
pal.append(solus)
pal.append(de_kitty('xmonad-solus', 'Tearout', C / 'distro/solus/xmonad/home/.config/xmonad/kitty-theme.conf',
                    'Colloid-Tearout-Dark', 'Colloid-Tearout-Dark', {'urgent': '#CC967B'}))
blueland = de_json('sway-cachyos', C / 'sway/home/.config/sway/themes/blueland.json')
blueland['icones_base'] = 'Breeze e Breeze Dark'
pal.append(blueland)
feeeedox = de_json('hyprland-cachyos', C / 'hyprland/home/.config/hypr/themes/feeeedox.json')
feeeedox['icones_base'] = 'Colloid-Dark'
pal.append(feeeedox)
for sway_slug in ('ayu-mirage', 'base2tone-space', 'dracula-blue',
                  'ic-green-ppl-lost', 'taerminal', 'yesterday-night'):
    sway_palette = de_json('sway-cachyos', C / 'sway/home/.config/sway/themes' / f'{sway_slug}.json')
    sway_palette['icones_base'] = {
        'ayu-mirage': 'Colloid-Teal-Dark',
        'base2tone-space': 'Colloid-Orange-Dark',
        'dracula-blue': 'Colloid-Dark',
        'ic-green-ppl-lost': 'Colloid-Teal-Dark',
        'taerminal': 'Colloid-Yellow-Dark',
        'yesterday-night': 'Colloid-Nord-Dark',
    }[sway_slug]
    pal.append(sway_palette)
for rice in ('mango', 'mango-cachyos'):
    for f in sorted((P / 'palettes' / rice).glob('*.json')):
        pal.append(json.loads(f.read_text()))

idx = []
for p in pal:
    p['gtk_zip'], p['icones_zip'] = zip_de('gtk', p['gtk']), zip_de('icons', p['icones'])
    o = P / 'palettes' / p['rice'] / f"{p['slug']}.json"
    o.parent.mkdir(parents=True, exist_ok=True)
    conteudo = json.dumps(p, ensure_ascii=False, indent=1) + '\n'
    if not o.exists() or o.read_text() != conteudo:
        o.write_text(conteudo)
    entry = ({k: p[k] for k in ('nome', 'rice', 'esquema', 'gtk', 'icones', 'gtk_zip', 'icones_zip')} |
             {'arquivo': str(o.relative_to(P)), 'bg': p['ui']['bg'], 'accent': p['ui']['accent']})
    for k in ('icones_base', 'starship_template'):
        if p.get(k):
            entry[k] = p[k]
    idx.append(entry)
(P / 'index.json').write_text(json.dumps(idx, ensure_ascii=False, indent=1) + '\n')
print(f'{len(pal)} paletas')
