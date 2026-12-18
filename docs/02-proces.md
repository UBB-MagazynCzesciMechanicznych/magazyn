# Główny proces biznesowy

Proces: **obsługa zapytania klienta o część**.
Technika: BPMN 2.0.
Legenda znajduje się pod diagramem.

[![Proces BPMN](diagrams/proces-bpmn.png)](diagrams/proces-bpmn.png)

Kliknij obraz, aby zobaczyć pełny rozmiar.

Źródło: [proces-bpmn.drawio](diagrams/proces-bpmn.drawio).

## Uczestnicy

- **Klient** (osobny basen): pyta o część, daje dokumenty, odbiera część.
- **Sprzedawca**: wyszukuje, rezerwuje i zamawia część.
- **Kierownik magazynu**: zatwierdza wydanie, reklamuje dostawy, koryguje stan.
- **Magazynier**: przyjmuje dostawę, pobiera i wydaje część.
- **Dostawca** (osobny basen): dostarcza zamówione części.

## Ścieżka główna

1. Klient pyta o część.
2. Sprzedawca wyszukuje część w systemie.
3. Część jest dostępna, więc sprzedawca ją rezerwuje.
4. Klient dostaje wiadomość, że część czeka.
5. Część nie jest kontrolowana.
6. Magazynier pobiera część z półki.
7. Magazynier pakuje i wydaje część klientowi.

## Decyzje

| Bramka | Tak | Nie |
|---|---|---|
| Część dostępna? | Rezerwacja części. | Zamówienie u dostawcy. |
| Wszystko zgodne? | Przyjęcie i odłożenie na półkę. | Reklamacja u dostawcy. |
| Część kontrolowana? | Kierownik sprawdza dokumenty klienta. | Pobranie z półki. |
| Wydanie zatwierdzone? | Pobranie z półki. | Sprzedawca informuje klienta o odmowie. |

## Brak części

1. Sprzedawca zamawia część u dostawcy.
2. Sprzedawca podaje klientowi termin.
3. Magazynier czeka na dostawę.
4. Magazynier sprawdza dostawę z zamówieniem.
5. Zgodną dostawę odkłada na półkę.
6. System powiadamia sprzedawcę o dostawie.
7. Proces wraca do rezerwacji części.

## Sytuacje wyjątkowe

**Niezgodna dostawa.**
Zgodne pozycje magazynier przyjmuje od razu.
Niezgodne pozycje kierownik reklamuje u dostawcy.
Magazynier czeka na brakujące części.

**Brak części na półce.**
System pokazuje stan, ale półka jest pusta.
Magazynier przerywa pobieranie.
Kierownik koryguje stan magazynu.
System sam anuluje rezerwację.
Sprzedawca informuje klienta o opóźnieniu.
Wydanie zostaje wstrzymane.

## Zakończenia procesu

- **Część wydana**: klient dostał część.
- **Odmowa wydania**: kierownik nie zatwierdził części kontrolowanej.
  System sam anuluje wtedy rezerwację.
- **Wydanie wstrzymane**: półka była pusta, stan poprawiony.

## Legenda

| Symbol | Znaczenie |
|---|---|
| Koło z kopertą | Start od wiadomości |
| Podwójne koło z kopertą | Czekanie na wiadomość |
| Zaokrąglony prostokąt | Zadanie |
| Romb z X | Bramka: decyzja albo złączenie ścieżek |
| Koło z błyskawicą na zadaniu | Wyjątek podczas zadania |
| Grube koło | Koniec procesu |
| Ciągła strzałka | Kolejność zadań |
| Przerywana strzałka | Wiadomość między uczestnikami |
