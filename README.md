# Skrypty ETL w Pythonie

Repozytorium zawiera skrypty do przetwarzania i czyszczenia surowych danych tekstowych z wykorzystaniem standardowej biblioteki Pythona.

## Zawartość
* **`parser_ocen.py`** – mini-pipeline ETL, ktory zapisuje surowy raport z ocenami do pliku, bezpiecznie go odczytuje (`try/except`), wyciaga przedmioty i oceny za pomocą wyrazen regularnych (`re`), oblicza srednia przy użyciu slownika i eksportuje wynik do osobnego pliku tekstowego.

* **`agregator_gieldy.py`** - mini-data-pipeline, ktory oblicza obrot spolek gieldowych, za pomoca regex wyciaga potrzebne dane z z surowych logów transakcyjnych nastepnie za pomoca slownika osobno dla kazdej spolki oblicza jej obrot i zwraca wynik.