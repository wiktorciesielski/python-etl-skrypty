def agregator_regex():
    obrot_spolek = {}
    for i in log_xtb:
        wynik_regexa = re.findall(
            r"TCKR: (\w+) \| ACT: (\w+) \| QTY: (\d+) \| PRICE: \$([\d.]+)", i
        )
        if wynik_regexa:
            ticker, akcja, ilosc, cena = wynik_regexa[0]
            cena = float(cena)
            ilosc = int(ilosc)
            obrot_spolek[ticker] = obrot_spolek.get(ticker, 0) + ilosc * cena
    print(obrot_spolek)


agregator_regex()
