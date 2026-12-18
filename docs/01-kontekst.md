# Kontekst projektu

## Wizja

MałyMagazyn to prosty system magazynowy dla małych firm.
Szybko pokazuje, czy firma ma daną część.
Prowadzi stany, rezerwacje, dostawy i wydania.
Każda zmiana stanu zostaje zapisana w historii.

## Firma testowa: FirmaPytanie

Do testów używamy firmy o nazwie FirmaPytanie.
Nazwa pochodzi od pytania klientów: „Czy macie tę część?”.
Firma sprzedaje części mechaniczne i motoryzacyjne.
Części pasują do różnych pojazdów i urządzeń:

- samochody osobowe i motocykle,
- ciężarówki i ciągniki siodłowe (TIR),
- ambulanse i wozy strażackie,
- pralki i inne urządzenia z napędem,
- czołgi, wozy opancerzone i śmigłowce,
- zwykły i specjalistyczny sprzęt wojskowy.

Niektóre części są oznaczone jako kontrolowane.
Dotyczy to głównie części do sprzętu wojskowego.
Wydanie takiej części wymaga zgody kierownika.

## Problem

Firma prowadzi stany w arkuszu kalkulacyjnym.
Sprzedawca nie wie, czy część leży na półce.
Klient długo czeka na odpowiedź.
Braki wychodzą dopiero przy pobieraniu z półki.
Nikt nie wie, kto i dlaczego zmienił stan.

## Cele

- Sprzedawca odpowiada klientowi w ciągu minuty.
- Stan w systemie zgadza się z półką.
- Części kontrolowane wychodzą tylko za zgodą kierownika.
- Każda zmiana stanu ma autora i powód.

## Zakres

**W zakresie:**

- katalog części z numerami katalogowymi i zamiennikami,
- wyszukiwanie po numerze, nazwie i modelu pojazdu lub urządzenia,
- jeden magazyn z lokalizacjami na półkach,
- rezerwacja części dla klienta,
- zamówienia u dostawców i przyjęcie dostaw,
- wydanie części klientowi,
- korekta stanu po liczeniu,
- konta użytkowników i role.

**Poza zakresem:**

- faktury i księgowość,
- sklep internetowy,
- wiele magazynów,
- aplikacja mobilna.

## Aktorzy

| Aktor | Rola | Używa systemu? |
|---|---|---|
| Klient | Pyta o część i ją odbiera. | Nie |
| Sprzedawca | Wyszukuje, rezerwuje i zamawia części. | Tak |
| Magazynier | Przyjmuje dostawy, pobiera i wydaje części. | Tak |
| Kierownik magazynu | Prowadzi katalog, zatwierdza wyjątki, zarządza kontami. | Tak |
| Dostawca | Dostarcza zamówione części. | Nie |

W małej firmie kierownik jest też administratorem systemu.

## Słownik

| Pojęcie | Znaczenie |
|---|---|
| Numer katalogowy | Unikalny kod części w katalogu. |
| Zamiennik | Inna część, która zastępuje oryginał. |
| Część kontrolowana | Część wydawana tylko za zgodą kierownika. |
| Lokalizacja | Miejsce na półce, np. R2-P3. |
| Rezerwacja | Część odłożona dla konkretnego klienta. |
| Stan dostępny | Stan na półkach minus rezerwacje. |
| Korekta | Zmiana stanu po liczeniu, z powodem. |
| Model | Model pojazdu lub urządzenia, do którego pasuje część. |
| MVP | Najmniejsza działająca wersja systemu. |
