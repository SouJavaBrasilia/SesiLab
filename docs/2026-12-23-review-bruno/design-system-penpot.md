# SESI LAB · Gestão de estoque — Design system

Canonical specification for the "bruno-review-Web" Penpot file (`44a908ac-e72e-813b-8008-fe93705d8415`).
Reference screen: board **"HU14 · T40 · 01 · Listagem de turmas · Desktop"** (`55a8be4a-e1bc-8059-8008-edeaef53d6a6`).

Local library colours use `path` = group and `name` = name, exactly as listed below.

## Colour palette

| Group/Name | Hex | Use |
|---|---|---|
| Marca/Primária | #005CA9 | primary buttons, links, active accents, sidebar bg |
| Marca/Primária escura | #003B8F | hover/pressed, sidebar selected item |
| Marca/Primária suave | #EFF6FF | info/selected backgrounds |
| Marca/Ciano | #4AB8F0 | brand accent (illustration only) |
| Marca/Verde | #52AE32 | brand accent |
| Marca/Laranja | #E84910 | brand accent |
| Marca/Amarelo | #FFD100 | brand accent |
| Texto/Principal | #1E293B | headings, body |
| Texto/Secundário | #52627A | labels, secondary text |
| Texto/Sutil | #64748B | helper text, placeholders (min) |
| Texto/Inverso | #FFFFFF | text on primary |
| Superfície/Fundo | #F8FAFC | page background |
| Superfície/Card | #FFFFFF | cards, inputs |
| Superfície/Cabeçalho tabela | #F1F5F9 | table header |
| Superfície/Borda | #E2E8F0 | card/table borders, dividers |
| Superfície/Borda forte | #CBD5E1 | input & secondary-button borders |
| Navegação/Fundo | #005CA9 | sidebar |
| Navegação/Selecionado | #003B8F | sidebar active item |
| Navegação/Texto | #FFFFFF | sidebar items |
| Navegação/Texto suave | #D6EAF8 | sidebar icons, sub-labels, section titles |
| Navegação/Divisória | #2F75AE | sidebar divider lines |
| Status/Sucesso | #166534 | success text |
| Status/Sucesso suave | #DCFCE7 | success bg |
| Status/Perigo | #B91C1C | error/destructive |
| Status/Perigo suave | #FEE2E2 | error bg |
| Status/Atenção | #B45309 | warning text |
| Status/Atenção suave | #FEF3C7 | warning bg |
| Status/Info | #1E40AF | info text |

## Typography

Inter only. Weights 400/500/600/700. Minimum size **11 px** (captions/section labels),
helper 12, body 13–14, card titles 16/600, section 18/600, page title 28/700, KPI 28/600.
Line height 1.3.

## Layout (desktop 1440)

Sidebar x0 w240 (fill #005CA9, 1px divider #2F75AE at x239); header x240 w1200 h64 white
with a 2px #005CA9 bottom line at y62; breadcrumb x280 y22 Inter 13 #52627A; content column
x280 → 1400 (w1120); page title y88; cards radius 10, white, 1px #E2E8F0 inside stroke;
24px gaps.

## Mobile 390

Header h64 #005CA9 with "SESI LAB / Gestão de estoque" and a 44×44 menu button;
content x18 → 372.

## Controls

Buttons h44 radius 8 (primary fill #005CA9 text white 14/600; secondary white + #CBD5E1
stroke text #005CA9; destructive fill #B91C1C text white; link: no box, text #005CA9).

Inputs h44 radius 6 white, 1px #CBD5E1; label 13/600 #1E293B 6px above; helper 12 #64748B
4px below; error: stroke #B91C1C, message 12 #B91C1C.

Badges h26 radius 13 text 12/600 (Ativo #DCFCE7/#166534; Inativo #F1F5F9/#52627A;
perfil #EFF6FF/#1E40AF).

Mobile tap targets ≥ 44×44.

## Apply / audit

- All pages use Inter; no text below 11 px.
- Audit: `penpot/scripts/00-audit.js` (read-only, all pages).
- The component library ("Componentes") uses only palette colours; no off-palette entries remain there.
- Known off-palette leftovers on "Telas" after the colour remap: `#A2A2A2` (26, text glyphs where the
  mapping explicitly targets non-text shapes only), `#55461C` / `#6E5B2E` (2 + 2, T61 warning text),
  `#FECDD3` (2, HU09 alert stroke), `#000000` (1, stray success symbol), `#F0DFB5` (1, T61 warning
  stroke), `#F7F8FA` (1, 00 · Login · Mobile board fill), `#9EDCF8` (1, 00 · Login · Mobile
  subtitle).
