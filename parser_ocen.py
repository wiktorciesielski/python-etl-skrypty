import re


def policz_srednia():
    srednia = 0
    ilosc_przedmiotow = 0
    suma_ocen = 0
    raport_surowy = "UKSW Informatyka, semestr 1 | ZALICZENIE | Analiza_Mat: 4.5, Logika: 5.0, C: 4.0"
    with open("baza_ocen.txt", "w", encoding="utf-8") as plik:
        plik.write(raport_surowy)
    try:
        with open("baza_ocen.txt", "r", encoding="utf-8") as f:
            dane = f.read()

    except IOError:
        print("blad I0")
        return
    dane = dane.split("|")
    dane = str(dane)
    wyciagarka = re.findall(r"(\w+): (\d\.\d)", dane)
    dziennik = {}
    for klucz, wartosc in wyciagarka:
        dziennik[klucz] = float(wartosc)
    ilosc_przedmiotow = len(dziennik)
    suma_ocen = sum(dziennik.values())
    srednia = suma_ocen / ilosc_przedmiotow
    with open("wynik_koncowy.txt", "w", encoding="utf-8") as plik:
        plik.write(f"Średnia studenta wynosi: {srednia}")

    print(f"Średnia studenta wynosi: {srednia}")


policz_srednia()
