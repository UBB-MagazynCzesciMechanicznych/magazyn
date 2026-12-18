# Wymagania

## Priorytety MoSCoW

- **Must**: bez tego system nie działa.
- **Should**: ważne, ale MVP przetrwa bez tego.
- **Could**: miły dodatek, jeśli starczy czasu.
- **Won't**: świadomie pomijamy w tej wersji.

Must obejmuje wszystkie kroki procesu z diagramu BPMN.

## Wymagania funkcjonalne

### US-01 Wyszukanie części · Must

Jako sprzedawca chcę wyszukać część, aby szybko odpowiedzieć klientowi.

- Szukam po numerze, nazwie lub modelu pojazdu albo urządzenia.
- Wynik pokazuje stan dostępny i lokalizację.
- Wynik pojawia się w ciągu dwóch sekund.

### US-02 Katalog części · Must

Jako kierownik chcę dodawać części, aby katalog był kompletny.

- Numer katalogowy jest wymagany i unikalny.
- Część ma nazwę, kategorię i pasujące modele.
- Część można oznaczyć jako kontrolowaną.

### US-03 Rezerwacja części · Must

Jako sprzedawca chcę zarezerwować część, aby czekała na klienta.

- Rezerwacja zmniejsza stan dostępny.
- Nie da się zarezerwować więcej niż stan dostępny.
- Anulowanie rezerwacji przywraca stan dostępny.

### US-04 Zamówienie u dostawcy · Must

Jako sprzedawca chcę zamówić brakującą część, aby uzupełnić stan.

- Zamówienie zawiera dostawcę, części, ilości i termin.
- Zamówienie ma status: wysłane, przyjęte lub reklamowane.
- Zamówienie może wskazywać klienta, który czeka.

### US-05 Przyjęcie dostawy · Must

Jako magazynier chcę przyjąć dostawę, aby części trafiły na półkę.

- Porównuję dostawę z zamówieniem.
- Zgodne części dostają lokalizację i zwiększają stan.
- Niezgodne części nie zwiększają stanu.
- Sprzedawca widzi, że zamówiona część przyszła.

### US-06 Wydanie części · Must

Jako magazynier chcę wydać część, aby klient ją odebrał.

- Lista pobrania pokazuje część, ilość i lokalizację.
- Wydanie zmniejsza stan i zamyka rezerwację.
- Część kontrolowana wymaga wcześniejszej zgody kierownika.

### US-07 Zgoda na część kontrolowaną · Must

Jako kierownik chcę zatwierdzać wydania, aby chronić części kontrolowane.

- Widzę listę wydań czekających na zgodę.
- Zapisuję numer sprawdzonego dokumentu odbiorcy.
- Zatwierdzam albo odrzucam z podaniem powodu.
- Odrzucenie automatycznie anuluje rezerwację.

### US-08 Konta i role · Must

Jako kierownik chcę nadawać role, aby ograniczyć dostęp.

- Role: sprzedawca, magazynier, kierownik.
- Każda rola ma dostęp tylko do swoich operacji.
- Zablokowane konto nie może się zalogować.

### US-09 Niezgodna dostawa · Must

Jako kierownik chcę rozpatrzyć niezgodną dostawę, aby zgłosić reklamację.

- Zapisuję typ niezgodności: brak, nadmiar, uszkodzenie, zła część.
- Reklamacja ma status i datę.

### US-10 Korekta stanu · Must

Jako kierownik chcę skorygować stan, aby zgadzał się z półką.

- Korekta wymaga powodu.
- Korekta zostaje w historii z autorem i datą.

### US-11 Zamienniki · Should

Jako sprzedawca chcę widzieć zamienniki, aby zaproponować inną część.

- Wynik wyszukiwania pokazuje dostępne zamienniki.
- Kierownik przypisuje zamienniki do części.

### US-12 Historia zmian stanu · Should

Jako kierownik chcę przeglądać historię, aby wyjaśniać różnice w stanie.

- Filtruję po części, osobie i dacie.
- Historii nie da się edytować ani usunąć.

### US-13 Alert niskiego stanu · Could

Jako sprzedawca chcę widzieć niskie stany, aby wcześniej zamówić części.

- Kierownik ustawia stan minimalny dla części.
- Lista pokazuje części poniżej minimum.

### US-14 Czytnik kodów kreskowych · Could

Jako magazynier chcę skanować kody, aby szybciej wydawać części.

- Zeskanowany kod wypełnia pole numeru katalogowego.

### Won't (w tej wersji)

- Faktury i integracja z księgowością.
- Sklep internetowy i zamówienia online.
- Obsługa wielu magazynów.

## Wymagania niefunkcjonalne

| ID | Obszar | Wymaganie |
|---|---|---|
| NFR-01 | Wydajność | Wyszukiwanie trwa do 2 s przy 10 000 części. |
| NFR-02 | Bezpieczeństwo | Hasła są przechowywane jako skróty, nie jawnie. |
| NFR-03 | Bezpieczeństwo | Serwer sprawdza rolę przy każdej operacji. |
| NFR-04 | Spójność | Stan nigdy nie spada poniżej zera. |
| NFR-05 | Audyt | Każda zmiana stanu i decyzja kierownika ma autora, datę, powód. |
| NFR-06 | Kopie | Kopia bazy powstaje raz na dobę. |
| NFR-07 | Użyteczność | Interfejs jest po polsku. |
| NFR-08 | Użyteczność | Po godzinie szkolenia pracownik sam rezerwuje część. |
| NFR-09 | Zgodność | Działa w Chrome, Edge i Firefox. |
| NFR-10 | Zgodność | Działa na ekranie od 10 cali, także w pionie. |
