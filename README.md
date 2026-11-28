# Site GLÀmour (prévia)

- Gerar: `python3 assets-src/build.py` (dentro de `site/`). Imagem do link: `python3 assets-src/make_og.py`.
- `WHATSAPP_NUMBER` fica no começo do `<script>` em `assets-src/index.src.html` (vazio na prévia; ex.: `"393490915058"`).
- Horários: objeto `ORARI` no script (minutos desde a meia-noite, horário de Roma). Teste com `?t=19:30&d=6` (d: 0 = domingo).
- Faixas de horário por ocasião: objeto `FASCE`.
- Fotos: posts do Instagram @glamourtermoli (HD) e quadros dos reels (720x1280 / 576x1024) extraídos com ffmpeg; ver `../docs/frames/`.
- Logo: `assets-src/simbolo.py` (vetor desenhado a partir do reel do logo de 23/10/2026).
