# Wzorzec projektowy: Stan (State)

Źródło: [katalog refactoring.guru, Stan](https://refactoring.guru/pl/design-patterns/state).

## Problem

Rezerwacja części przechodzi przez kilka stanów.
W każdym stanie dozwolone są inne operacje.

| Stan | Co wolno zrobić |
|---|---|
| Czeka na zgodę | Zatwierdzić, odrzucić, anulować. |
| Do wydania | Wydać, anulować. |
| Wydana | Nic, to stan końcowy. |
| Anulowana | Nic, to stan końcowy. |

Bez wzorca każda metoda ma własny ciąg warunków:

```python
def wydaj(self):
    if self.status == "Anulowana": raise ...
    elif self.status == "Wydana": raise ...
    elif self.status == "Czeka na zgodę": raise ...
    else: self.status = "Wydana"
```

Te same warunki powtarzają się w każdej metodzie.
Łatwo wtedy o błąd, np. wydanie anulowanej rezerwacji.
Najgroźniejszy błąd to wydanie części kontrolowanej bez zgody.
Dotyczy to np. części do sprzętu wojskowego.

## Miejsce w systemie

Wzorzec łączy dwa moduły serwera.
Pierwszy to Stany i rezerwacje.
Drugi to Wydania, zgody i korekty.
Historia rezerwacji trafi potem do Dziennika zmian.

Fragment obejmuje proces BPMN od rezerwacji do wydania.

| Element BPMN | Operacja w kodzie |
|---|---|
| Zarezerwuj część | `Rezerwacja(...)` |
| Bramka „Część kontrolowana?” | Wybór stanu początkowego |
| Bramka „Wydanie zatwierdzone?”: Tak | `zatwierdz()` |
| Bramka „Wydanie zatwierdzone?”: Nie | `odrzuc()` |
| Pobierz część z półki | Brak osobnego stanu |
| Spakuj i wydaj część | `wydaj()` |
| Brak na półce, po korekcie stanu | `anuluj()`, woła system |

Fragment realizuje US-07 i zgodę z US-06.
Historia z datą i autorem spełnia NFR-05.
Flaga `blokuje_stan` przygotowuje US-03.
Liczenie stanu magazynu jest poza tym fragmentem.
Role sprawdza moduł Logowanie i role.
Ten fragment ufa przekazanemu autorowi operacji.

## Jak działa

- `Rezerwacja` to kontekst wzorca.
- `StanRezerwacji` to abstrakcyjny stan.
- `StanAktywny` zbiera wspólne anulowanie.
- Każdy stan konkretny to osobna klasa.
- Rezerwacja przekazuje każdą operację do bieżącego stanu.
- Stan sprawdza, czy operacja jest dozwolona.
- Jeśli tak, stan tworzy kolejny stan.
- Jeśli nie, stan rzuca `NiedozwolonaOperacja`.
- Każda zmiana trafia do historii z datą.
- Historii i danych nie da się zmienić z zewnątrz.

## Diagram klas

[![Diagram klas](diagrams/klasy-wzorzec-stan.png)](diagrams/klasy-wzorzec-stan.png)

Źródło: [klasy-wzorzec-stan.drawio](diagrams/klasy-wzorzec-stan.drawio).

## Dlaczego Stan, a nie inny wzorzec

| Wzorzec | Dlaczego nie |
|---|---|
| Strategia | Strategie nie wiedzą o sobie. Stany znają następny stan. |
| Łańcuch zobowiązań | Dobry do kolejnych sprawdzeń, ale nie opisuje przejść. |
| Obserwator | Przydatny do powiadomień, ale nie pilnuje zasad. |
| Polecenie | Dobre do historii operacji, ale nie blokuje błędnych kroków. |

Stan najlepiej pasuje do naszego procesu.
Zgoda kierownika to przejście między stanami.
Zasady każdego stanu są w jednej klasie.
Nowy stan to nowa klasa.
Zmieniamy tylko stany, które do niego prowadzą.
Każdy stan łatwo przetestować osobno w etapie TDD.

## Kod i demo

| Plik | Zawartość |
|---|---|
| [magazyn/rezerwacja.py](../magazyn/rezerwacja.py) | Kontekst, stany, status, wpis historii. |
| [magazyn/bledy.py](../magazyn/bledy.py) | Wyjątek `NiedozwolonaOperacja`. |
| [magazyn/demo.py](../magazyn/demo.py) | Cztery scenariusze z procesu BPMN. |

Uruchomienie z katalogu głównego:

```
python -m magazyn.demo
```

Potrzebny jest tylko Python 3.10 lub nowszy.
Logika nie używa konsoli, plików ani bazy danych.
Wypisywanie na ekran jest tylko w pliku demo.

## Przygotowanie do TDD

- Zegar można podać w konstruktorze.
- Test poda stałą datę, więc wynik będzie powtarzalny.
- Stan sprawdzamy przez `status`, czyli wartość `StatusRezerwacji`.
- Zmiana tekstu na ekranie nie zepsuje testów.
