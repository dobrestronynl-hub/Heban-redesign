# HEBAN – wizualizacja dla klienta

Statyczna, responsywna makieta nowej strony HEBAN w języku holenderskim, przygotowana przez DobreStrony.nl. Strona główna i 10 podstron usługowych/produktowych korzystają z oryginalnego logo, autorskich ikon i wspólnego arkusza CSS. Bez panelu prezentacyjnego i hotspotów. Przejścia do usług prowadzą bezpośrednio do podstron. Animacje wejścia: tekst hero 3,2 s (kolejno), fotografia 4,2 s po wejściu w pole widzenia, sekcje 3,4 s, zdjęcia sekcji 3,8 s, linia dachu 5,2 s. Zrównoważona krzywa ruchu i obsługa prefers-reduced-motion.

## Podgląd

https://dobrestronynl-hub.github.io/Heban-redesign/

GitHub Pages: gałąź main, katalog / (root). Lokalnie: python -m http.server 8000, następnie http://localhost:8000.

Wszystkie strony zachowują noindex,nofollow. Formularz ma wyłącznie funkcję demonstracyjną i nie wysyła ani nie zapisuje danych. Zdjęcia pochodzą z odwołań do istniejącej witryny HEBAN; dostępność i prawa do zdjęć trzeba potwierdzić przed wdrożeniem produkcyjnym. Zdjęcia ilustracyjne nie są przedstawiane jako potwierdzone realizacje.

## Testy i audyt

Skrypt scripts/test-demo.py służy do testów makiety w Chromium (Python Playwright). Plik AUDYT.md i skrypt scripts/pagespeed.mjs są zachowane jako materiały techniczne poza interfejsem klienta. Próba Google PSI 30.11.2026 nie zwróciła raportu; nie podajemy fikcyjnych punktacji.

Nie zmieniać działającej strony heban.nl, jej hostingu ani DNS w ramach tej wizualizacji.
