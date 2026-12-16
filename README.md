# Aplikace Kartičky (více předmětů: BN02 Železniční stavby II, Městské komunikace) – předání do nového chatu/projektu

Vlož tenhle soubor do nového chatu nebo projektu. Je v něm všechno, co je potřeba, aby se dalo pokračovat.

## Kde aplikace je
- **GitHub (hlavní zdroj):** https://github.com/ThePeaRRy/Karticky (veřejný, větev `main`)
- **Web (GitHub Pages):** https://thepearry.github.io/Karticky
- **Claude Artifact:** https://claude.ai/artifact/SH4CGUxehX28qiUH1daaHW (slug ccb255d9-8d35-4f61-a5e3-388300129749)

## Struktura repozitáře
- `manifest.webmanifest`, `icon/` – název „Kartičky“ a ikona pro plochu telefonu
- `index.html` – hotová aplikace v jednom souboru (generuje se, ručně needitovat)
- `template.html` – šablona (HTML, CSS, JS), sem patří změny vzhledu a logiky
- `data/*.json` – obsah:
  - **Železniční stavby II (zs2):** `spodek.json`, `svrsek.json`, `vyhybky.json` = kartičky a lehký kvíz, `*_tezke.json` = těžké otázky, `zs2_obrazky_vypracovani.json` = obrázky (base64) a celá vypracování velkých otázek (pole `full`, obrázky přes `data-img`)
  - **Městské komunikace (mk):** `mk.json` = kartičky (vč. osnov velkých otázek, id `mkNN-00`) a lehký kvíz, `mk_tezke.json` = těžké otázky, `mk_vypracovani.json` = celá vypracování, `mk_img/*.jpg` = obrázky (načítají se jako soubory z webu, ne base64)
- `build.py` – složí data a šablonu do `index.html`
- `chess/stockfish.js` – šachový engine (Stockfish.js 11 asm, Web Worker)
- `video/`, `tools/video_gen.py` – MP4 pro obraz v obraze (ffmpeg + PIL): `python3 tools/video_gen.py zs2` nebo `mk` (mk zapíše i `video/mk_videa.json` s délkami)

## Obsah a funkce
- **Přepínač předmětu** nahoře v hlavičce (Železniční stavby II / Městské komunikace). Volba se pamatuje (`karticky-predmet`), každý předmět má vlastní postup.
- **Městské komunikace:** 239 kartiček (13 velkých otázek podle přednášek), 94 lehkých a 82 těžkých kvízových otázek, okruhy Uspořádání, Návrhové prvky, Křižovatky, Chodci a BBÚ, Parkování, Zklidnění a další; 6 videí. Zdroj: Výpisky z přednášek (PDF, 86 stran).
- **Železniční stavby II:** 204 kartiček, 111 lehkých a 151 těžkých kvízových otázek, 34 velkých otázek s celým vypracováním
- Záložky:
  - **Kartičky:** režim Celé otázky nebo Malé kartičky; odpověď je vidět hned, tah doprava = Umím, doleva = Neumím (nebo tlačítka). U MK jsou celé otázky rozdělené na části po ~3 kartičkách (id `P-mkNN-k`)
  - **Kvíz:** obtížnost Mix, Jen těžké a velké, Jen velké, Jen lehké
  - **Kostky:** padající kostky, otázka po každém dílku („ADHD mód“)
  - **Šachy:** bot ≈ 800/1200/1500/1900 Elo přes Skill Level, výchozí 1500, otázka před každým tahem, dvojklik nezoomuje (touch-action: manipulation)
  - **Video:** otázka 6 s, odpověď 9 s
  - **Přehled**
- Postup se ukládá v telefonu (localStorage, klíč `zs2-karticky-v1` pro BN02 a `mk-karticky-v1` pro MK). **Při úpravách zachovat `id` karet**, jinak se postup ztratí.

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
