# Guia — nome do tema no GTK e no tema de ícones

Regra: **todo GTK ou tema de ícones ajustado para um tema de rice leva o nome do tema.**
Se mexeu em qualquer coisa (cor, fundo, destaque, pastas, cantos), o resultado ganha nome próprio. Nunca editar o tema
original no lugar e nunca deixar um tema alterado com o nome do upstream.

## Formato

| Família da base | Formato | Exemplos |
|---|---|---|
| Colloid (GTK e ícones) | `Colloid-<Tema>-<Dark\|Light>` (o tema entra onde o upstream põe a cor: `Colloid-Teal-Dark`) | `Colloid-Taerminal-Dark`, `Colloid-YorumiMist-Light`, `Colloid-Juicy-Dark` |
| Adwaita, Graphite, Tela-circle e Nordzy (variantes compartilhadas) | `<Família>-<Tema>-<Dark\|Light>` | `Adwaita-Gruvbox-Dark`, `Graphite-Foco-Light`, `Tela-circle-Gruvbox-Dark`, `Nordzy-Nord-Dark` |
| Outras (Gruvbox, Tokyonight…) | `<Base completa>-<Tema>` | `Gruvbox-Light-Belafonte`, `Gruvbox-Plus-Light-Belafonte`, `Gruvbox-Plus-Dark-Traffic` |

- `<Tema>`: nome do tema do rice (o de Gogh) em CamelCase, sem espaços nem acentos: Yorumi Mist → `YorumiMist`,
  IC Green PPL Lost → `ICGreen`, Liquid Carbon → `LiquidCarbon`.
- GTK e ícones do mesmo tema usam o **mesmo nome** quando a família é a mesma (`Colloid-Taerminal-Dark` nos dois).
- Escuro/claro sempre explícito no fim, para Colloid (`-Dark`/`-Light`).
- Os pacotes compartilhados usam nomes sem referência ao rice, ambiente gráfico ou distribuição. O campo `rice` e a pasta da paleta registram sua origem.

## Quando usar

- Recolorir fundo/destaque do GTK → `gtk-recolor.py <base> <Colloid-Tema-Dark> <fundo> <destaque>`.
- Recolorir as pastas → `icons-recolor.py <base> <Colloid-Tema-Dark> <cor-da-pasta> <cor-nova>` (herda da base).
- Ajuste que não é de cor (ex.: cantos retos): também ganha o nome do tema (`Colloid-Juicy-Dark` = Colloid-Dark com cantos retos).
- Tema do upstream usado **sem alteração** mantém o nome original (`Colloid-Teal-Dark`, `Gruvbox-Light`, `Dracula`).

## Cuidados

- **Não renomear um tema que outros rices usam.** Copiar com o nome novo e trocar só no rice ajustado
  (ex.: `Colloid-Dark-Square` continua para o xmonad do Alpine/Solus/Void e o mango Hinterlands; o do CachyOS virou `Colloid-Juicy-Dark`).
  Antes: `grep -r "<nome>"` no ORCA/Cachy e nas homes (`/mnt/pool/@*home/pio/.config`).
- Atualizar todos os lugares que citam o tema: `themes/*.json` do rice, `xsettingsd.conf`, `gtkrc-2.0`, `GTK_THEME` no `<rice>-one`,
  `icon-theme` do rofi, `TEMA.txt`.
- Instalar em `/home/share/.themes` e `/home/share/.icons` (PC multiboot: vale em todas as distros); no Void local, `~/.themes` e `~/.icons`.
- Ícones derivados: `gtk-update-icon-cache -f -q <pasta>` depois de gerar.
- Registrar aqui em `palette/`: zip em `gtk/` ou `icons/`, rodar `gerar-paletas.py` e `previa.py`, e anotar no PROGRESSO do rice.
