# Železniční stavby II – kartičky

Kartičky (otázka → odpověď, Umím / Neumím) a kvíz ke zkoušce BN02 Železniční stavby II: spodek, svršek, výhybky a vstupní otázky.

- `index.html` – hotová aplikace v jednom souboru (otevři v prohlížeči, funguje i offline).
- `data/*.json` – kartičky a kvízové otázky podle okruhů.
- `template.html` + `build.py` – z nich se `index.html` skládá (náčrty se vkládají jako obrázky přímo do stránky).

Postup učení se ukládá v prohlížeči (localStorage).

## Šachy
Záložka Šachy: před každým tahem otázka z kvízu, hraje se proti Stockfishi se sníženou úrovní (≈ 800 až 1900 Elo, jen orientačně).
- `chess/stockfish.js` – Stockfish.js 11 (asm.js, npm balíček `stockfish@11.0.0`), licence GPL-3.0 v `chess/STOCKFISH_LICENSE_GPL3.txt`, zdrojový kód: https://github.com/nmrugg/stockfish.js
- `chess/chess.js` – chess.js 0.13.4 (BSD-2, `chess/CHESSJS_LICENSE.txt`), do `index.html` je vložený při sestavení.
