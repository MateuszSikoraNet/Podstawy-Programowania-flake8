# Podstawy Programowania - statyczna analiza kodu z flake8

Ćwiczenia dotyczące sprawdzania stylu kodu narzędziem [flake8](https://flake8.pycqa.org/) z przedmiotu
Podstawy Programowania.

## Jak utworzyć własne repozytorium z tego szablonu

Zanim rozpoczniesz rozwiązywanie zadań, musisz utworzyć własną kopię tego projektu na swoim koncie GitHub. Projekt ten jest przygotowany jako **szablon (template)**. Aby to zrobić, postępuj zgodnie z poniższymi krokami:

1. Upewnij się, że jesteś zalogowany na swoje konto GitHub.
2. Na stronie głównej tego repozytorium (nad listą plików, po prawej stronie) znajdź i kliknij zielony przycisk **"Use this template"**.
3. Z rozwijanego menu wybierz opcję **"Create a new repository"**.
4. W formularzu tworzenia nowego repozytorium:
   * **Owner:** Wybierz swoje konto studenta.
   * **Repository name:** Nazwij swoje repozytorium zgodnie z następującym szablonem `grupa-nralbumu-Nazwisko-Imie-flake8` (np. `INF-1-12-26-27Z-12345-Sikora-Mateusz-flake8`).
   * **Privacy:** Wybierz **Public** (publiczne).
5. Kliknij przycisk **"Create repository from template"** na dole strony.
6. GitHub wygeneruje dla Ciebie nowe repozytorium, zawierające wszystkie pliki z tego szablonu, ale z czystą historią commitów.
7. Otwórz terminal, sklonuj swoje **nowo utworzone** repozytorium na dysk (`git clone <link-do-twojego-repo>`) i przejdź do instrukcji poniżej.

## Jaki jest cel

W pliku `src/gradebook.py` jest gotowa klasa `Gradebook` - dziennik ocen jednego studenta. Potrafi dodać ocenę
z przedmiotu, policzyć średnią, sprawdzić zaliczenie, wskazać najlepszy przedmiot i wypisać raport.
**Kod działa poprawnie** - wszystkie testy przechodzą. Jest jednak napisany niechlujnie: łamie zasady stylu
[PEP 8](https://peps.python.org/pep-0008/) i zawiera zbędne elementy (np. nieużywane importy).

Twoim zadaniem jest **poprawić kod w `src/gradebook.py` tak, aby `flake8` nie zgłaszał żadnego błędu**,
a testy dalej przechodziły.

Zadanie jest zaliczone, gdy:

* `flake8` nie zgłasza **żadnego** błędu,
* wszystkie testy przechodzą,
* w `src` nie ma komentarzy `# noqa` (wyciszają błędy zamiast je naprawiać).

Tego typu zmiana - poprawa wyglądu i jakości kodu **bez zmiany jego działania** - nazywa się **refaktoryzacją**.
Testy są tu Twoją siatką bezpieczeństwa: jeśli po zmianie któryś test się wywali, to znaczy, że zmieniłeś
nie tylko styl, ale i działanie kodu.

Potrzebujesz **aktualnej wersji uv**. Pythona 3.12, 3.13 lub 3.14 uv znajdzie na komputerze,
a jeśli go nie ma, **sam go pobierze**. CI działa na wszystkich trzech wersjach.

## Struktura repozytorium

| Plik | Co zawiera |
|---|---|
| `src/gradebook.py` | klasa `Gradebook` łamiąca zasady stylu - **tu poprawiasz kod** |
| `tests/test_gradebook.py` | pełne testy klasy `Gradebook` (**nie zmieniaj ich**) |
| `pyproject.toml` | konfiguracja projektu, narzędzia `flake8` i `pytest` w grupie `dev` |
| `uv.lock` | dokładne wersje wszystkich pakietów |
| `.github/workflows/flake8.yml` | CI uruchamiające testy i `flake8` |

Plików `tests/test_gradebook.py`, `pyproject.toml`, `uv.lock` i `.github/workflows/flake8.yml` **nie zmieniaj**.
Nie dodawaj też plików konfiguracyjnych flake8 (`.flake8`, `setup.cfg`, `tox.ini`) - CI i tak je pomija
(flaga `--isolated`), więc wyłączenie w nich reguł nic nie da.

## Czym jest flake8

`flake8` to narzędzie do **statycznej analizy kodu**: czyta kod źródłowy, **nie uruchamiając go**, i wypisuje
miejsca, które łamią reguły. Łączy trzy narzędzia, a każde z nich ma swój prefiks w kodzie błędu:

| Prefiks | Narzędzie | Co sprawdza |
|---|---|---|
| `E` / `W` | [pycodestyle](https://pycodestyle.pycqa.org/) | styl według PEP 8: odstępy, wcięcia, puste linie, długość linii (`E` - błąd, `W` - ostrzeżenie) |
| `F` | [pyflakes](https://github.com/PyCQA/pyflakes) | logiczne usterki: nieużywane importy i zmienne, niezdefiniowane nazwy |
| `C9` | [mccabe](https://github.com/PyCQA/mccabe) | złożoność funkcji (domyślnie wyłączone) |

Każda linia raportu wygląda tak:

```
src/gradebook.py:4:15: E225 missing whitespace around operator
```

| Część | Znaczenie |
|---|---|
| `src/gradebook.py` | plik |
| `4` | numer linii |
| `15` | numer kolumny (znak w linii) |
| `E225` | kod reguły |
| `missing whitespace around operator` | opis problemu |

Kody, które pojawią się w tym zadaniu, i co z nimi zrobić:

| Kod | Problem | Jak poprawić |
|---|---|---|
| `F401` | moduł zaimportowany, ale nieużywany | usuń import |
| `F841` | zmienna przypisana, ale nigdy nieużyta | usuń zmienną |
| `E401` | kilka importów w jednej linii (`import os, sys`) | każdy import w osobnej linii |
| `E111` | wcięcie, które nie jest wielokrotnością 4 spacji | wcięcia zawsze po 4 spacje |
| `E201` / `E202` | spacja zaraz po `(` / `[` albo przed `)` / `]` | `f( x )` → `f(x)` |
| `E203` | spacja przed `:` | `if x :` → `if x:` |
| `E225` | brak spacji wokół operatora | `a=1` → `a = 1`, `a>=b` → `a >= b` |
| `E231` | brak spacji po przecinku | `(1,2)` → `(1, 2)` |
| `E261` / `E262` | komentarz w linii: za mało spacji przed `#` / brak spacji po `#` | `x = 1  # komentarz` |
| `E301` / `E302` / `E303` | zła liczba pustych linii | 1 pusta linia między metodami, 2 przed klasą i funkcją, nie więcej |
| `E501` | linia dłuższa niż 79 znaków | podziel linię |
| `E701` | kilka instrukcji w jednej linii (`if x: return`) | ciało `if` w osobnej linii |
| `E711` | porównanie z `None` przez `==` / `!=` | `x is None`, `x is not None` |
| `E713` | `not x in y` | `x not in y` |
| `E741` | niejednoznaczna nazwa zmiennej (`l`, `O`, `I` - łatwo pomylić z `1` i `0`) | nadaj zmiennej opisową nazwę |
| `W291` / `W293` | spacje na końcu linii / w pustej linii | usuń białe znaki |
| `W391` | pusta linia na końcu pliku | plik ma się kończyć jednym znakiem nowej linii |

Opis każdej reguły z przykładami znajdziesz w dokumentacji:

* https://flake8.pycqa.org/en/latest/user/error-codes.html (kody `F`)
* https://pycodestyle.pycqa.org/en/latest/intro.html#error-codes (kody `E` i `W`)
* https://peps.python.org/pep-0008/

Na co uważać:

* **Nie zmieniaj działania kodu.** Np. zamiana `x == None` na `x is None` jest bezpieczna, ale usunięcie
  całej linii, „bo flake8 się czepia”, już nie musi być. Po każdej poprawce uruchom testy.
* **Komentarz `# noqa` to nie poprawka.** Wycisza błąd, ale go nie usuwa. CI odrzuca każdy `noqa` w `src`.
* **Popraw kod samodzielnie**, bez automatycznych formaterów (`black`, `autopep8`, `ruff format`).
  Celem zadania jest poznanie reguł, a formater nie naprawi np. nieużywanej zmiennej ani nazwy `l`.

## Przygotowanie środowiska

Wszystkie komendy uruchamiaj **z głównego katalogu repozytorium**.

Zainstaluj uv (jednorazowo, globalnie dla użytkownika) zgodnie z instrukcją w dokumentacji:
https://docs.astral.sh/uv/getting-started/installation/

Sprawdź instalację:

```bash
uv --version                     # powinno pokazać uv 0.x.y
```

**Nie tworzysz** ręcznie `venv`. uv samo zakłada wirtualne środowisko projektu w katalogu `.venv`
i instaluje do niego `flake8` oraz `pytest` (grupa `dev` instaluje się domyślnie):

```bash
uv sync
```

Polecenia uruchamiasz w tym środowisku przez `uv run ...` (np. `uv run flake8 src`).
Środowisko leży w katalogu `.venv` (przydaje się do wskazania interpretera w IDE). Nie commitujesz go -
jest w `.gitignore`.

## Jak uruchomić flake8

### Cały kod

```bash
uv run flake8 src
```

Na początku pracy flake8 zgłosi **40 błędów**. Na końcu nie ma wypisać nic - brak wyniku oznacza sukces.

### Z fragmentem kodu, w którym jest błąd

```bash
uv run flake8 --show-source src
```

### Podsumowanie: ile jest błędów każdego rodzaju

```bash
uv run flake8 --statistics --count src
```

### Tylko wybrane reguły

```bash
uv run flake8 --select=F src          # tylko błędy pyflakes (nieużywane importy i zmienne)
uv run flake8 --select=E711,E713 src  # tylko te dwie reguły
```

## Jak uruchomić testy

```bash
uv run pytest -v
```

Flaga `-v` (verbose) wypisuje nazwy testów. Bez niej zobaczysz tylko kropki.
Testy przechodzą już na starcie i **mają przechodzić przez cały czas**.

## Tryb pracy krok po kroku

1. Zainstaluj środowisko: `uv sync`.
2. Uruchom testy: `uv run pytest -v`. Wszystkie są zielone.
3. Uruchom `uv run flake8 src` i wybierz jeden rodzaj błędu (np. `F401`).
4. Przeczytaj opis reguły w tabeli wyżej lub w dokumentacji i popraw **wszystkie** jej wystąpienia.
5. Uruchom ponownie testy i flake8. Testy mają być zielone, a błędów mniej.
6. Zrzuć pracę do Gita i wyślij na GitHub
   (np. `git add src/gradebook.py && git commit -m "Usunięcie nieużywanych importów (F401)" && git push`).
   Rób tak po **każdym** poprawionym rodzaju błędu.
   Lepiej wiele małych commitów niż jeden duży.
7. Powtarzaj, aż `uv run flake8 src` nie wypisze nic.

## CI

Każdy push odpala automatycznie workflow GitHub Actions
(`.github/workflows/flake8.yml`) osobno dla Pythona 3.12, 3.13 i 3.14. Workflow:

1. instaluje uv i wybraną wersję Pythona,
2. instaluje pakiety dokładnie w wersjach z `uv.lock` (`uv sync --locked`),
3. uruchamia testy (`pytest`),
4. sprawdza, czy w `src` nie ma komentarzy `# noqa`,
5. uruchamia `flake8 --isolated src` - z domyślnymi regułami, bez względu na pliki konfiguracyjne.

Jeśli którykolwiek test nie przechodzi, w `src` jest `noqa` **albo** flake8 zgłasza choć jeden błąd,
CI jest czerwone.

Na starcie CI jest czerwone - to normalne. Zadanie jest skończone,
gdy **CI jest zielone na wszystkich trzech wersjach Pythona**.
