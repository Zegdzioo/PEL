# Podstawy elektroniki – opracowanie pytań na kolokwium 2026/2027

Statyczna strona HTML z rozwiązaniami wszystkich 35 pytań z listy tematów na kolokwium wykładowe z Podstaw elektroniki: przy każdym pytaniu polecenie (dokładna treść z listy) i rozwiązanie. Rozwiązania oparte na materiałach z wykładów 1–7.

- `index.html` – cała strona: wyszukiwarka pytań po tytule lub numerze (skrót klawiszowy `/`), spis treści, wzory w KaTeX ładowanym z CDN jsDelivr,
- `img/` – 37 rysunków SVG (schematy i charakterystyki),
- `zrodla/` – źródła: rozwiązania w Markdown (`src/t1.md` … `src/t7.md`), treść poleceń (`polecenia.py`), skrypty rysunków (`figs/`) i skrypt budujący.

## Hosting na GitHub Pages

1. W repozytorium wejdź w **Settings → Pages**.
2. W sekcji **Build and deployment** wybierz **Source: Deploy from a branch**, gałąź **main**, folder **/ (root)** i zapisz.
3. Po ok. minucie strona będzie pod adresem `https://zegdzioo.github.io/PEL/`.

Plik `.nojekyll` wyłącza przetwarzanie przez Jekyll, więc strona jest serwowana bez zmian.

## Przebudowa po zmianach w treści

```bash
pip install markdown schemdraw matplotlib
cd zrodla
python3 figs/f1.py   # … f7.py – tylko jeśli zmieniasz rysunki (zapisują do zrodla/build/img)
python3 build.py ..  # generuje ../index.html i kopiuje rysunki do ../img
```
