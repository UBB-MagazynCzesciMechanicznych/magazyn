# Przypadki użycia

![Diagram przypadków użycia](diagrams/przypadki-uzycia.png)

Źródło: [przypadki-uzycia.drawio](diagrams/przypadki-uzycia.drawio).

Na diagramie są tylko użytkownicy systemu.
Klient i Dostawca nie logują się do systemu.
Kierownik magazynu pełni też rolę administratora.
Diagram pokazuje przypadki z priorytetem Must.

## Relacje

- **«include»**: rezerwacja zawsze zaczyna się od wyszukania.
- **«extend»**: zgoda kierownika tylko dla części kontrolowanej.
- **«extend»**: rozpatrzenie tylko przy niezgodnej dostawie.

## Powiązania

| Przypadek użycia | Historia | Moduł serwera |
|---|---|---|
| Wyszukaj część | US-01 | Katalog części i zamienniki |
| Zarezerwuj część | US-03 | Stany i rezerwacje |
| Zamów część u dostawcy | US-04 | Zamówienia, dostawy i reklamacje |
| Przyjmij dostawę | US-05 | Zamówienia, dostawy i reklamacje |
| Rozpatrz niezgodną dostawę | US-09 | Zamówienia, dostawy i reklamacje |
| Wydaj część klientowi | US-06 | Wydania, zgody i korekty |
| Zatwierdź wydanie części kontrolowanej | US-07 | Wydania, zgody i korekty |
| Skoryguj stan magazynu | US-10 | Wydania, zgody i korekty |
| Zarządzaj katalogiem części | US-02 | Katalog części i zamienniki |
| Zarządzaj kontami i rolami | US-08 | Logowanie i role |

## UC-01 Wydaj część klientowi

**Aktor główny:** Magazynier.
**Aktor pomocniczy:** Kierownik magazynu.
**Cel:** klient odbiera zarezerwowaną część.

**Warunki początkowe:**

- Magazynier jest zalogowany.
- Część ma aktywną rezerwację.
- Część kontrolowana ma już zgodę kierownika.

**Scenariusz główny:**

1. Magazynier otwiera listę rezerwacji do wydania.
2. System pokazuje część, ilość i lokalizację.
3. Magazynier pobiera część z półki.
4. Magazynier potwierdza pobranie w systemie.
5. System zmniejsza stan i zamyka rezerwację.
6. Magazynier pakuje i wydaje część klientowi.

**Scenariusze alternatywne:**

- **1a. Część kontrolowana bez zgody.**
  Rezerwacja nie trafia na listę do wydania.
  Kierownik najpierw sprawdza dokumenty odbiorcy.
  Po odmowie system anuluje rezerwację.
- **3a. Brak części na półce.**
  Magazynier zgłasza brak w systemie.
  Kierownik koryguje stan z podaniem powodu.
  System anuluje rezerwację.
  Sprzedawca informuje klienta o opóźnieniu.

**Warunki końcowe:**

- Stan jest mniejszy o wydaną ilość.
- Historia zawiera wydanie, autora i datę.

## UC-02 Przyjmij dostawę

**Aktor główny:** Magazynier.
**Aktor pomocniczy:** Kierownik magazynu.
**Cel:** zgodne części trafiają na półkę i do stanu.

**Warunki początkowe:**

- Magazynier jest zalogowany.
- Istnieje zamówienie u dostawcy.

**Scenariusz główny:**

1. Magazynier wybiera zamówienie z listy.
2. System pokazuje zamówione części i ilości.
3. Magazynier wpisuje faktycznie dostarczone ilości.
4. System porównuje dostawę z zamówieniem.
5. Magazynier wybiera lokalizację dla każdej części.
6. System zwiększa stan i zapisuje przyjęcie.
7. System powiadamia sprzedawcę o przyjętej dostawie.

**Scenariusze alternatywne:**

- **4a. Dostawa niezgodna.**
  System zapisuje niezgodność: brak, nadmiar, uszkodzenie, zła część.
  Zgodne części przyjmujemy normalnie.
  Niezgodne części nie zwiększają stanu.
  Kierownik zgłasza reklamację dostawcy.
- **4b. Część spoza zamówienia.**
  System traktuje ją jak niezgodność: zła część.

**Warunki końcowe:**

- Stan zawiera tylko zgodne części.
- Zamówienie ma status przyjęte albo reklamowane.
