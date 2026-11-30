# HEBAN — redesign concept

Niezależne, statyczne demo sprzedażowe DobreStrony.nl, bez ingerencji w produkcyjne heban.nl.

## Uruchomienie

Otwórz `index.html` w przeglądarce albo uruchom lokalny serwer `python -m http.server 8000`. Wersja demo nie ma zależności npm ani back-endu. Zdjęcia są odwołaniami do materiałów publikowanych na obecnej stronie Heban i mogą wymagać połączenia z internetem. Nie są przedstawiane jako zweryfikowane realizacje. Logo jest roboczą interpretacją obecnego znaku. Przed publikacją produkcyjną uzgodnić prawa do zdjęć, podmienić stocki na zdjęcia rzeczywistych prac, zatwierdzić logo i skompresować media lokalnie. 

## Funkcjonalności

- 17 klikalnych Hot Points z treścią PL/NL, lista zmian i widok czysty.
- Porównanie z obecną stroną (link do oryginału, opis zmian).
- 10 podstron przykładowych usług i produktów oraz ich interaktywne podglądy.
- Audyt techniczny (obserwacje potwierdzone odrębnie od hipotez i celów).
- Formularz lokalny: walidacja, preselekt usługi, opcjonalne zdjęcia. Nie wysyła ani nie zapisuje danych.
- Brak analityki i cookies w demie. Wszystkie strony demo posiadają meta robots noindex,nofollow. Nie jest to ostateczna implementacja WordPress.

## GitHub Pages

1. Utwórz nowe publiczne repozytorium `heban-redesign` na koncie `dobrestronynl-hub` (publiczny kod i demo oznaczają publiczny dostęp; jeśli ma być prywatne, wybierz prywatne repozytorium i odpowiednią usługę podglądu).
2. Rozpakuj archiwum, prześlij **zawartość** folderu do głównego katalogu repozytorium w gałęzi `main`.
3. W Settings → Pages wybierz Deploy from a branch, `main`, `/(root)` i Save.
4. Po zakończeniu publikacji sprawdź adres pokazywany przez GitHub Pages. Nie zmieniaj DNS ani hostingu heban.nl.

Nie udało się utworzyć nowego repozytorium przez dostępne połączenie GitHub. Nie modyfikowano istniejących repozytoriów. Archiwum jest przygotowane do przesłania.

## Pomiary

Próba Google PSI 30.11.2026: brak raportu dla mobile i desktop, więc brak punktacji. Skrypt `node scripts/pagespeed.mjs https://www.heban.nl/` wykonuje oba pomiary i zapisuje wynik JSON (wymaga połączenia z Google; opcjonalnie `PSI_API_KEY`). Można podać adres opublikowanej wersji demonstracyjnej. Cele nie są wynikami.

`test-results.json`: wykonane lokalnie testy Chromium (bez pobierania zewnętrznych zdjęć) na 1440, 390 i 320 px.

## Identyfikacja HEBAN / wersja ujednolicona

Strona główna i wszystkie 10 podstron korzystają z oryginalnego logo przekazanego przez użytkownika (`assets/heban-logo.png`), wspólnego arkusza `assets/site.css`, autorskich ikon SVG dla dziesięciu usług i wspólnego lekkiego skryptu `assets/site.js`. Krótkie animacje wejścia respektują `prefers-reduced-motion`. Liczby i powtarzalne kafelki zastąpiono bardziej redakcyjnym układem; 17 Hot Points na stronie głównej pozostaje dostępnych. Podglądy usług prowadzą również do pełnych stron. Zdjęcia istniejącej witryny pozostają zewnętrzne i są opisane jako ilustracyjne; do wdrożenia produkcyjnego należy je zastąpić zweryfikowanymi, zoptymalizowanymi plikami. Wszystkie strony demo nadal mają `noindex,nofollow`.
