# Paletas ORCA (rices revisados)

O catálogo reúne as paletas dos rices. A pasta e o campo `rice` registram a origem. Os pacotes GTK e de ícones podem ser usados em outros rices.

![prévia](previa.png)

**Nomes:** GTK/ícones ajustados sempre levam o nome do tema — ver [GUIA-NOMENCLATURA.md](GUIA-NOMENCLATURA.md).

## Estrutura

- `palettes/<rice>/<tema>.json` — uma paleta por arquivo:
  - `nome`, `rice`, `origem` (Gogh), `esquema` (dark/light), `gtk`, `icones`, `cursor` (Vimix-cursors)
  - `ui`: cores da interface — `bg` (fundo = kitty), `bg2` (painéis/bordas inativas), `fg`, `accent` (destaque: workspace ativo, bordas, prompt),
    `accent2` (secundário), `urgent`, e extras do rice (`bg3`, `muted`, `orange`, `ativo`, `borda`)
  - `ansi`: as 16 cores do terminal (0–7 normais, 8–15 brilhantes)
  - `gtk_zip` / `icones_zip`: zip deste pacote quando o tema é sob medida; `null` = tema do upstream (instalar da fonte)
  - Campos opcionais: `terminal` com fundo, texto, cursor e seleção; `icones_base` com a base de ícones herdada; `starship_template` com o caminho do prompt circular reutilizável.
- `index.json` — lista de todas as paletas (para scripts)
- `gtk/*.zip` → `~/.themes` · `icons/*.zip` → `~/.icons`
- `starship/*.toml` — templates de prompt referenciados por `starship_template`
- `gerar-paletas.py` lê os rices do repositório e as paletas já exportadas em `palettes/mango/` e `palettes/mango-cachyos/` para atualizar o catálogo e o índice.
- `previa.py` — refaz `previa.png` (ImageMagick)

## Paletas

| Tema | Rice | Esquema | Fundo / destaque | GTK | Ícones |
|---|---|---|---|---|---|
| Charcoal Light | i3 | light | `#CABDA0` / `#645538` | Gruvbox-Light | Tela-circle-brown-light (zip) |
| Elic | i3 | dark | `#4A453E` / `#FFC005` | Colloid-Elic-Dark (zip) | Colloid-Yellow-Dark (zip) |
| Nova | i3 | dark | `#3C4C55` / `#7FC1CA` | Colloid-Nova-Dark (zip) | Colloid-Nord-Dark |
| Oslo | i3 | dark | `#3F4451` / `#4AA5F0` | Colloid-Oslo-Dark (zip) | Colloid-Dark |
| Ayu Mirage | niri | dark | `#1F2430` / `#73D0FF` | Colloid-AyuMirage-Dark (zip) | Colloid-Teal-Dark |
| Base2Tone Space | niri | dark | `#24242E` / `#EC7336` | Colloid-Base2Tone-Dark (zip) | Colloid-Orange-Dark |
| Belafonte Day | niri | light | `#D5CCBA` / `#97522C` | Gruvbox-Light-Belafonte (zip) | Gruvbox-Plus-Light-Belafonte (zip) |
| Dracula Blue | niri | dark | `#282A36` / `#6272A4` | Colloid-DraculaBlue-Dark (zip) | Colloid-DraculaBlue-Dark (zip) |
| Dracula Cyan | niri | dark | `#282A36` / `#8BE9FD` | Colloid-DraculaCyan-Dark (zip) | Colloid-DraculaCyan-Dark (zip) |
| IC Green PPL Lost | niri | dark | `#3A3D3F` / `#2CB868` | Colloid-ICGreen-Dark (zip) | Colloid-ICGreen-Dark (zip) |
| Liquid Carbon | niri | dark | `#303030` / `#0099CC` | Colloid-Dark | Colloid-LiquidCarbon-Dark (zip) |
| Taerminal | niri | dark | `#26282A` / `#FFFCB7` | Colloid-Taerminal-Dark (zip) | Colloid-Taerminal-Dark (zip) |
| Tempus Spring | niri | dark | `#283A37` / `#36C08E` | Colloid-TempusSpring-Dark (zip) | Colloid-TempusSpring-Dark (zip) |
| Yesterday Night | niri | dark | `#343D46` / `#81A2BE` | Colloid-Yesterday-Dark (zip) | Colloid-Yesterday-Dark (zip) |
| Yorumi Mist | niri | light | `#BDBFCB` / `#42608A` | Colloid-YorumiMist-Light (zip) | Colloid-YorumiMist-Light (zip) |
| Ulisses | niri | dark | `#0e1521` / `#A48C6D` | Colloid-Ulisses-Dark (zip) | Colloid-Ulisses-Dark (zip) |
| Traffic | dwm-cachyos | dark | `#282C30` / `#C1A088` | Gruvbox-Dark-Medium | Gruvbox-Plus-Dark-Traffic (zip) |
| Brushtrees Dark | dwm-gentoo | dark | `#485867` / `#86B3B3` | Colloid-Brushtrees-Dark (zip) | Colloid-Teal-Nord-Dark |
| Seoulbones Dark | dwm-alpine | dark | `#4B4B4B` / `#97BDDE` | Colloid-Seoulbones-Dark (zip) | Colloid-Seoulbones-Dark (zip) |
| Lunaria Eclipse | dwm-solus | dark | `#323F46` / `#7D96B2` | Colloid-Dark-Nord | Colloid-Nord-Dark |
| Juicy | xmonad-cachyos | dark | `#212121` / `#2BF1FF` | Colloid-Juicy-Dark (zip) | Colloid-Teal-Dark |
| Tearout | xmonad-solus | dark | `#34392D` / `#D7C483` | Colloid-Tearout-Dark (zip) | Colloid-Tearout-Dark (zip) |
| Ayu Mirage | mango | dark | `#3D465C` / `#D7B442` | Adwaita-AyuMirage-Dark (zip) | Tela-circle-AyuMirage-Dark (zip) |
| Catppuccin Frappé | mango | dark | `#636988` / `#C8D5F3` | Adwaita-CatppuccinFrappe-Dark (zip) | Colloid-CatppuccinFrappe-Dark (zip) |
| dwm | mango | dark | `#6C757D` / `#6B8EAE` | Adwaita-Dwm-Dark (zip) | Nordzy-dark |
| Everforest V1 | mango | dark | `#3D525C` / `#94D742` | Adwaita-Everforest-Dark (zip) | Colloid-Everforest-Dark (zip) |
| Foco Dark | mango | dark | `#495057` / `#999999` | Graphite-Foco-Dark (zip) | Tela-circle-grey-dark |
| Foco Light | mango | light | `#ADB5BD` / `#2B2B2B` | Graphite-Foco-Light (zip) | Tela-circle-Foco-Light (zip) |
| Gruvbox | mango | dark | `#5C4F3D` / `#E7B78D` | Adwaita-Gruvbox-Dark (zip) | Tela-circle-Gruvbox-Dark (zip) |
| Kanagawa | mango | dark | `#3D3D5C` / `#E6C384` | Adwaita-Kanagawa-Dark (zip) | Papirus-Dark |
| Miasma | mango | dark | `#5C5C3D` / `#CAD742` | Adwaita-Miasma-Dark (zip) | Tela-circle-Miasma-Dark (zip) |
| Nord | mango | dark | `#3D475C` / `#52BDDA` | Adwaita-Nord-Dark (zip) | Nordzy-Nord-Dark (zip) |
| One Dark Pro | mango | dark | `#3D475C` / `#7DB5E3` | Adwaita-OneDarkPro-Dark (zip) | Tela-circle-OneDarkPro-Dark (zip) |
| Osaka Jade | mango | dark | `#3D5C4F` / `#5BDC9C` | Adwaita-OsakaJade-Dark (zip) | Tela-circle-OsakaJade-Dark (zip) |
| Palenight | mango | dark | `#3D415C` / `#89B4F0` | Adwaita-Palenight-Dark (zip) | Colloid-Palenight-Dark (zip) |
| Ristretto | mango | dark | `#5C4A3D` / `#F2C28F` | Adwaita-Ristretto-Dark (zip) | Papirus-Dark |
| Tokyo Night Storm | mango | dark | `#3D435C` / `#B0A7EC` | Adwaita-TokyoNightStorm-Dark (zip) | Colloid-TokyoNightStorm-Dark (zip) |

As [17 paletas do Mango compartilhado](palettes/mango-cachyos/) foram exportadas da configuração revisada no NixOS. A coleção inclui Everforest, Gruvbox Dark e Light, Hinterlands e Moodpeak V1 com quatro variantes cada, Moodpeak V2, Oxocarbon Dark, Tsukiyo e Whale. Tsukiyo usa os temas upstream `Colloid-Teal-Dark-Nord` e `Colloid-Teal-Nord-Dark`. As outras 16 paletas incluem ZIPs GTK e de ícones.

As 17 adaptações no [catálogo do Void local](palettes/mango/) reutilizam os pacotes do Mango compartilhado e registram o perfil da Waybar e o template do Starship. Everforest V2 é a adaptação do Everforest revisado no NixOS.

Dracula: o original (rosa #FF79C6 como secundária) saiu do niri em 2026-11-22; ficaram Dracula Blue (#6272A4) e Dracula Cyan (#8BE9FD) — a cor da variante é o destaque (starship, waybar, bordas, GTK, pastas) e o roxo #BD93F9 virou secundário.

## Instalar um tema

```sh
unzip -o gtk/Colloid-Taerminal-Dark.zip -d ~/.themes
unzip -o icons/Colloid-Taerminal-Dark.zip -d ~/.icons && gtk-update-icon-cache -f -q ~/.icons/Colloid-Taerminal-Dark
```

Para reutilizar um GTK de `palettes/mango/` em apps libadwaita, importe o `gtk-4.0/palette.css` do tema instalado no início de `~/.config/gtk-4.0/gtk.css`. Por exemplo, com os caminhos padrão e Gruvbox ativo:

```css
@import url("../../.themes/Adwaita-Gruvbox-Dark/gtk-4.0/palette.css");
```

## Dependências (temas do upstream que não estão zipados)

- **Ícones sob medida herdam da base** (só trazem as pastas): Colloid-Dark, Colloid-Teal-Dark, Colloid-Nord-Dark, Colloid-Light
  ([vinceliuice/Colloid-icon-theme](https://github.com/vinceliuice/Colloid-icon-theme)), Gruvbox-Plus-Dark/Light
  ([SylEleuth/gruvbox-plus-icon-pack](https://github.com/SylEleuth/gruvbox-plus-icon-pack)). Colloid-Yellow-Dark (base do Taerminal) vai zipado.
- **Colloid-Juicy-Dark** (xmonad do CachyOS; mesmo conteúdo do Colloid-Dark-Square usado pelo xmonad de outras distros) é só um ajuste de cantos que importa o Colloid-Dark ([vinceliuice/Colloid-gtk-theme](https://github.com/vinceliuice/Colloid-gtk-theme)).
- GTKs do upstream usados direto: Gruvbox-Light, Gruvbox-Dark-Medium (Fausto-Korpsvart/Gruvbox-GTK-Theme), Colloid-Dark; ícones Colloid-Orange-Dark.
- Para ícones com `icones_base`, instale também a base indicada. Os temas Colloid herdam do Breeze: instale `breeze-icons` no Alpine (`sudo apk add breeze-icons`), Solus (`sudo eopkg install breeze-icons`), Void (`sudo xbps-install -S breeze-icons`) ou Slackware (`sudo slackpkg install breeze-icons`).
- Cursor: Vimix-cursors em todos.

## Gerar novos (outras cores)

- GTK: `../scripts/gtk-recolor.py <base> <novo> <fundo|-> <destaque>` — desloca os cinzas da base para o fundo e troca o destaque
  (bases: Colloid-Dark, Colloid-Dark-Nord, Colloid-Yellow-Dark, Colloid-Light, Gruvbox-Light)
- Ícones: `../scripts/icons-recolor.py <base> <novo> <cor-da-pasta> <cor-nova>` — tema pequeno que herda da base, pastas recoloridas
- Todos os do niri: `../niri/niri-gtk-temas.sh [~/.themes] [~/.icons]`; os do i3: `../i3/gtk-colloid.py todos`

Awesome Void PC: nove paletas em `palettes/awesome-void-pc`, com o template circular `starship/awesome-void-pc.toml`. As variantes Dracula usam os arquivos `gtk/awesome-dracula-void.zip` e `icons/awesome-dracula-void.zip`; os ícones herdam Colloid-Dark e Breeze. Conferência visual pendente.

Os seis temas restantes do Awesome Void PC usam `gtk/awesome-void-pc.zip` e `icons/awesome-void-pc.zip`, com ícones derivados de Colloid e dependência Colloid-Dark/Breeze.
