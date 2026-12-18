# Architektura systemu

![Diagram architektury](diagrams/architektura.png)

Źródło: [architektura.drawio](diagrams/architektura.drawio).

## Styl

Aplikacja webowa w trzech warstwach.
Serwer to jeden program, czyli monolit.
To wystarcza dla małej firmy i czteroosobowego zespołu.

## Warstwy

| Warstwa | Co robi |
|---|---|
| Prezentacja | Strony w przeglądarce na komputerze lub tablecie. |
| Logika | Reguły magazynu, role i walidacja danych. |
| Dane | Relacyjna baza danych z historią zmian. |

## Moduły serwera

| Moduł | Odpowiada za |
|---|---|
| Logowanie i role | Konta, hasła, uprawnienia. |
| Katalog części i zamienniki | Części, kategorie, zamienniki, modele. |
| Stany i rezerwacje | Stan na półkach i rezerwacje. |
| Zamówienia, dostawy i reklamacje | Zamówienia, przyjęcia i reklamacje. |
| Wydania, zgody i korekty | Wydania, zgody kierownika, korekty. |
| Dziennik zmian | Historia: kto, co, kiedy, dlaczego. |

## Przepływ danych

1. Użytkownik loguje się w przeglądarce.
2. Przeglądarka wysyła żądanie przez HTTPS.
3. Serwer sprawdza rolę użytkownika.
4. Serwer zapisuje zmianę w jednej transakcji.
5. Ta sama transakcja zapisuje wpis w dzienniku.
6. Przeglądarka pokazuje nowy stan.

## Główne dane

- Użytkownik, Rola
- Część (ze stanem minimalnym), Kategoria, Zamiennik, Model
- Lokalizacja, Stan
- Dostawca, ZamówienieDostawy, Przyjęcie, Reklamacja
- Klient, Rezerwacja, ZgodaNaWydanie, Wydanie
- Korekta, WpisDziennika

## Bezpieczeństwo

- Hasła są przechowywane jako skróty.
- Serwer sprawdza uprawnienia przy każdej operacji.
- Dziennika zmian nie da się edytować.
- Baza ma kopię zapasową raz na dobę.
