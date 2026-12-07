# Stos technologiczny

Poniżej są cztery proste warianty.
Każdy pasuje do architektury z diagramu.
Zespół wybiera jeden wariant.

## Warianty

| Wariant | Serwer | Widoki | Baza danych |
|---|---|---|---|
| A. Python | Django | Szablony Django + Bootstrap | PostgreSQL |
| B. Java | Spring Boot | Thymeleaf + Bootstrap | PostgreSQL |
| C. C# | ASP.NET Core | Razor Pages + Bootstrap | SQL Server Express |
| D. PHP | Laravel | Blade + Bootstrap | MySQL |

## Uzasadnienie wariantów

**A. Python i Django** (polecany)

- Gotowe logowanie, role i panel administracyjny.
- Migracje bazy są wbudowane.
- Python jest prosty do nauki.

**B. Java i Spring Boot**

- Popularny na uczelniach i w firmach.
- Spring Security daje logowanie i role.
- Więcej konfiguracji niż w Django.

**C. C# i ASP.NET Core**

- Dobre narzędzia w Visual Studio.
- Wbudowane logowanie przez ASP.NET Identity.
- Naturalny wybór dla firm na Windowsie.

**D. PHP i Laravel**

- Tani hosting dostępny prawie wszędzie.
- Gotowe logowanie i migracje bazy.
- Łatwy start dla małej firmy.

## Dlaczego polecamy wariant A

Daje najwięcej gotowych funkcji przy małym nakładzie.
Panel administracyjny od razu obsługuje katalog części.
Cztery osoby szybko zbudują działające MVP.

## Wspólne narzędzia

| Narzędzie | Do czego |
|---|---|
| Git i GitHub | Kod i pull requesty z recenzją. |
| GitHub Actions | Automatyczne testy przy każdym PR. |
| Docker Compose | Ta sama baza u każdego w zespole. |
| diagrams.net (draw.io) | Diagramy w plikach .drawio i PNG. |
