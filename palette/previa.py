#!/usr/bin/env python3
"""previa.py — gera previa.png (uma linha por paleta: nome, fundo/destaques da interface e as 16 ANSI). Precisa do ImageMagick."""
import json, subprocess
from pathlib import Path
P = Path(__file__).resolve().parent
idx = json.load(open(P / 'index.json'))
W, H, S = 1380, 64, 30
F = subprocess.run(['fc-match', '-f', '%{file}', 'JetBrainsMono Nerd Font:bold'], capture_output=True, text=True).stdout or 'DejaVu-Sans'
cmd = ['magick', '-size', f'{W}x{H * len(idx) + 12}', 'xc:#1a1b1c', '-font', F]
for n, i in enumerate(idx):
    p = json.load(open(P / i['arquivo'])); u = p['ui']; y = 6 + n * H
    fg = u.get('fg', '#FFFFFF')
    cmd += ['-fill', u['bg'], '-draw', f'roundrectangle 6,{y} {W - 6},{y + H - 6} 8,8',
            '-fill', fg, '-pointsize', '15', '-annotate', f'+18+{y + 24}', p['nome'],
            '-fill', u['accent'], '-pointsize', '11', '-annotate', f'+18+{y + 44}', f"{p['rice']} · {p['gtk']} · {p['icones']}"]
    x = 600
    for k in ('bg2', 'fg', 'accent', 'accent2', 'urgent'):
        if k in u:
            cmd += ['-fill', u[k], '-draw', f'roundrectangle {x},{y + 8} {x + S},{y + 8 + S} 5,5',
                    '-fill', fg, '-pointsize', '9', '-annotate', f'+{x}+{y + 52}', k]
            x += S + 16
    x += 14
    for c in p['ansi'][:16]:
        cmd += ['-fill', c, '-draw', f'rectangle {x},{y + 8} {x + 24},{y + 8 + S}']
        x += 28
cmd.append(str(P / 'previa.png'))
subprocess.run(cmd, check=True)
print('previa.png')
