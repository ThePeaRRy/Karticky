# Aplikace Kartičky (BN02 Železniční stavby II) – předání do nového chatu/projektu

Vlož tenhle soubor do nového chatu nebo projektu. Je v něm všechno, co je potřeba, aby se dalo pokračovat.

## Kde aplikace je
- **GitHub (hlavní zdroj):** https://github.com/ThePeaRRy/Karticky (veřejný, větev `main`)
- **Web (GitHub Pages):** https://thepearry.github.io/Karticky
- **Claude Artifact:** https://claude.ai/artifact/SH4CGUxehX28qiUH1daaHW (slug ccb255d9-8d35-4f61-a5e3-388300129749)

## Struktura repozitáře
- `index.html` – hotová aplikace v jednom souboru (generuje se, ručně needitovat)
- `template.html` – šablona (HTML, CSS, JS), sem patří změny vzhledu a logiky
- `data/*.json` – obsah:
  - `spodek.json`, `svrsek.json`, `vyhybky.json` = kartičky a lehký kvíz
  - `*_tezke.json` = těžké otázky
  - velké otázky = celé vypracování (pole `full`, obrázky přes `data-img`)
- `build.py` – složí data a šablonu do `index.html`
- `chess/stockfish.js` – šachový engine (Stockfish.js 11 asm, Web Worker)
- `video/`, `tools/video_gen.py` – MP4 pro obraz v obraze (ffmpeg + PIL)

## Obsah a funkce
- 204 kartiček, 111 lehkých a 151 těžkých kvízových otázek, 34 velkých otázek s celým vypracováním
- Záložky:
  - **Kartičky:** režim Celé otázky nebo Malé kartičky
  - **Kvíz:** obtížnost Mix, Jen těžké a velké, Jen velké, Jen lehké
  - **Kostky:** padající kostky, otázka po každém dílku („ADHD mód“)
  - **Šachy:** bot ≈ 800/1200/1500/1900 Elo přes Skill Level, výchozí 1500, otázka před každým tahem, dvojklik nezoomuje (touch-action: manipulation)
  - **Video:** otázka 6 s, odpověď 9 s
  - **Přehled**
- Postup se ukládá v telefonu (localStorage, klíč `zs2-karticky-v1`). **Při úpravách zachovat `id` karet**, jinak se postup ztratí.

## Jak upravovat
1. Uprav `data/*.json` nebo `template.html`.
2. Spusť `python3 build.py`, ten vytvoří `index.html`.
3. Commit a push na `main`. Pages se aktualizují do minuty.

Testování šachů: headless prohlížeč přes file:// neumí spustit Worker, takže je potřeba lokální server (`python3 -m http.server`).

## Zdroje obsahu
Obsah vychází z vypracovaných otázek (66 skenů) a z poznámek z přednášek (Print.pdf). Teorie je i jako PDF tahák Tahak_BN02_teorie.pdf. Otázka Spodek 4 ve skenech chyběla.

## Licence knihoven
- `chess/stockfish.js` – Stockfish.js 11 (asm.js, npm balíček `stockfish@11.0.0`), licence GPL-3.0 v `chess/STOCKFISH_LICENSE_GPL3.txt`, zdrojový kód: https://github.com/nmrugg/stockfish.js
- `chess/chess.js` – chess.js 0.13.4 (BSD-2, `chess/CHESSJS_LICENSE.txt`), do `index.html` je vložený při sestavení.
