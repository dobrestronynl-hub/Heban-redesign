# Audyt wstępny Heban.nl — 30.11.2026

## Zweryfikowane obserwacje treści i zasobów

| Obserwacja | Znaczenie | Priorytet |
|---|---|---|
| Próba pobrania composiet/imgs/hero.jpg zgłosiła 19 436 016 B, a com2.jpg 20 761 599 B | Potencjalnie duży transfer na stronie produktowej. Nie ustalono, czy pliki są ładowane na home. | P1 |
| Strona główna: 245 mm, strona kompozytu: 250 mm | Niespójne parametry produktu, ryzyko błędnej wyceny. | P1 |
| Opisy szklenia i klas energetycznych różnią się między home a podstroną okien | Uzgodnić dane z kartami technicznymi; nie obiecywać konkretnego oszczędzania energii bez podstaw. | P1 |
| Godziny kontaktu różnią się na home i stronie kompozytu | Ujednolicić dane firmy i GBP po potwierdzeniu. | P1 |
| Menu ma 9 pozycji usługowych, opisy mieszają język holenderski i angielski | Uporządkować architekturę informacji, poprawić teksty i nazewnictwo. | P1 |
| Widget Instagram i elementy tłumaczenia widoczne w publicznej treści | Zbadać rzeczywisty wpływ zasobów na ładowanie, nie zakładać z góry. | P2 |

## Google PageSpeed Insights

Próbowano API Google dla mobile i desktop; brak dostępnych raportów. Nie ustalono LCP, INP, CLS ani wyniku Lighthouse. [Uruchom test](https://pagespeed.web.dev/analysis?url=https%3A%2F%2Fwww.heban.nl%2F).

| Metryka | Cel | Stan obecny |
|---|---|---|
| Performance mobile / desktop | 90+ / 95+ | Brak pomiaru |
| Accessibility / Best Practices / SEO | 95+ / 95+ / 95–100 | Brak pomiaru |
| LCP | ≤2,5 s | Brak pomiaru |
| INP | ≤200 ms | Brak pomiaru |
| CLS | ≤0,1 | Brak pomiaru |

## Zakres napraw

1. Przeprowadzić crawl, eksport GSC i PSI w obu trybach. Zachować wartościowe URL, przygotować mapę 301 oraz punkt odniesienia przed wdrożeniem.
2. Przetworzyć fotografie do AVIF/WebP, ustawić responsive srcset, wymiary, właściwy priorytet hero, lazy loading obrazów poza pierwszym ekranem. Wstępny budżet transferu hero: 150–250 kB dla telefonu; doprecyzować na podstawie jakości.
3. Zmierzyć TTFB, cachowanie, kompresję, critical CSS, liczbę żądań i skrypty blokujące renderowanie. Ograniczyć zewnętrzne widgety i fonty, sprawdzić TBT (laboratorium) oraz INP (dane terenowe).
4. Sprawdzić semantykę i dostępność (klawiatura, kontrast, formularze, alty), SEO techniczne, indeksację, canonical, sitemap, dane LocalBusiness na podstawie potwierdzonych danych.
5. Zatwierdzić realne zdjęcia, karty techniczne i zakres usług. Przy wdrożeniu WP zabezpieczyć formularz, aktualizacje i kopie. Testować na stagingu przed migracją.
6. Powtórzyć PSI 3 razy i porównać medianę per typ strony. Dane CrUX ocenić, jeśli dostępne, po odpowiednim czasie zbierania.

## Źródła

- https://www.heban.nl/
- https://heban.nl/composiet/index.html
- https://heban.nl/composiet/imgs/hero.jpg
- https://heban.nl/composiet/imgs/com2.jpg
- https://www.heban.nl/pvc-aluminium-ramen/
- https://www.heban.nl/contact-us/
- https://web.dev/articles/vitals
