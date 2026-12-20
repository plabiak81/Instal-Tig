# Instal-Tig: poprawki SEO podstron do przeglądu

Status: PROPOZYCJE, nie wdrożono do HTML. Priorytet: zachować dotychczasowe adresy URL, canonical, title i H1 do czasu porównania danych GSC na poziomie stron.

## Dane bazowe
Raport Search Console użytkownika za 3 miesiące: 65 kliknięć, 449 wyświetleń, CTR 14,5%, średnia pozycja 4,8. Dane zagregowane, nie przypisywać ich do konkretnej podstrony. Strona `spawanie-tig.html` jest w indeksie; `rurociagi-technologiczne.html` została zgłoszona do indeksowania. Mapa XML zgłasza błąd odczytu w raporcie, choć test na żywo potwierdził dostęp do pliku. Nie zmieniać sitemap/robots bez dalszej diagnozy.

## Mapa fraz i bezpieczne uzupełnienia

### 1. `rurociagi-technologiczne.html`
- Główna intencja: montaż rurociągów technologicznych; warianty: prefabrykacja rurociągów nierdzewnych, instalacje procesowe ze stali nierdzewnej, wykonawca rurociągów technologicznych.
- Zachować obecny title, H1, canonical i URL. Dodać sekcję H2 `Prefabrykacja i montaż rurociągów technologicznych` z opisem: pomiar, przygotowanie odcinków w warsztacie, montaż w zakładzie, wymagane dane do wyceny.
- Proponowany fragment do umieszczenia w treści (po weryfikacji oferty):

```html
<section aria-labelledby="prefabrykacja-rurociagow">
  <h2 id="prefabrykacja-rurociagow">Prefabrykacja i montaż rurociągów technologicznych</h2>
  <p>Instal-Tig realizuje rurociągi technologiczne ze stali nierdzewnej dla zakładów przemysłowych. Zakres prac może obejmować pomiar, prefabrykację odcinków w warsztacie i montaż na miejscu. Do przygotowania wyceny przydadzą się schemat instalacji, średnice rur, rodzaj medium i warunki montażu.</p>
  <p>Zobacz również <a href="spawanie-tig.html">spawanie TIG rurociągów nierdzewnych</a> oraz <a href="instalacje-dla-mleczarni.html">instalacje dla mleczarni</a>.</p>
</section>
```

### 2. `spawanie-tig.html`
- Intencja: spawanie TIG rurociągów nierdzewnych, spawanie instalacji przemysłowych, spawanie rur 304/316L.
- W kodzie już są: title, description, canonical, `Service`, `BreadcrumbList`, FAQ, linki do rurociągów i wyceny. NIE dublować.
- Dodać krótką sekcję H2 `Spawanie TIG rurociągów przemysłowych` pod opisem zakresu, odsyłającą do strony rurociągów. Nie sugerować posiadania spawania orbitalnego, certyfikatów ani konkretnych średnic bez potwierdzenia.
- Przykład tekstu: `Spawamy metodą TIG połączenia rur i kształtek ze stali nierdzewnej w instalacjach produktowych i pomocniczych. Dobór przygotowania złącza, osłony grani i obróbki po spawaniu zależy od wymagań procesu. Szczegóły montażu znajdziesz w ofercie rurociągów technologicznych.`

### 3. `instalacje-dla-mleczarni.html`
- Intencja: instalacje technologiczne dla mleczarni, rurociągi mleczarskie, montaż instalacji CIP.
- Strona już opisuje CIP, pasteryzatory, filtrację, zbiorniki i montaż w działającym zakładzie. NIE tworzyć konkurencyjnej kopii strony.
- Dodać jedynie udokumentowane studium przypadku: branża, problem, zakres, materiały, zdjęcia, rezultat, link do wyceny. Jeśli brak zgody klienta, anonimizować dane.

### 4. `konstrukcje-ze-stali-nierdzewnej.html`
- Intencja: konstrukcje wsporcze rurociągów, stelaże nierdzewne pod instalacje, prefabrykacja konstrukcji nierdzewnych.
- Dodać opis sposobu zbierania wymiarów, doboru rozwiązania pod obciążenia i warunki mycia oraz zdjęcie konkretnej realizacji z podpisem. Bez deklarowania parametrów nośności bez dokumentacji.
- Linkować kontekstowo do `rurociagi-technologiczne.html` i `podesty-ze-stali-nierdzewnej.html`.

### 5. `podesty-ze-stali-nierdzewnej.html`
- Intencja: podesty przemysłowe nierdzewne, pomosty technologiczne, platformy obsługowe.
- Dodać listę danych do wyceny: wysokość robocza, wymiary, przewidywane obciążenia, środowisko pracy, dostęp do urządzeń. Nie deklarować zgodności z konkretnymi normami bez dokumentów.
- Linkować do konstrukcji wsporczych i wyceny.

### 6. `oslony-maszyn-ze-stali-nierdzewnej.html`
- Intencja: osłony maszyn nierdzewne, obudowy urządzeń produkcyjnych, osłony maszyn na zamówienie.
- Dodać sekcję o wymaganiach wejściowych do zapytania: wymiary, sposób otwierania, środowisko mycia, dokumentacja maszyny. Nie deklarować certyfikacji bezpieczeństwa całej maszyny bez potwierdzenia.
- Linkować do konstrukcji nierdzewnych i wyceny.

## Kontrola przed publikacją
1. Zmierzyć w GSC wyświetlenia, kliknięcia i zapytania dla każdej strony osobno (okres bazowy 3 miesiące).
2. Nie zmieniać URL, canonical, title, H1, danych firmy ani schematów bez uzasadnienia.
3. Dodać tylko unikalne, potwierdzone treści; bez upychania fraz i bez fikcyjnych realizacji.
4. Sprawdzić linki, HTML, dostępność mobilną i wyświetlanie po wdrożeniu.
5. Zmiany HTML przygotować w osobnym PR, aby móc porównać diff przed publikacją.
