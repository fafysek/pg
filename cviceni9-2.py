def filtruj_cisla(typ, cisla):
    vysledek = []

    for cislo in cisla:
        if typ == "kladna" and cislo > 0:
            vysledek.append(cislo)
        elif typ == "zaporna" and cislo < 0:
            vysledek.append(cislo)
        elif typ == "suda" and cislo % 2 == 0:
            vysledek.append(cislo)
        elif typ == "licha" and cislo % 2 != 0:
            vysledek.append(cislo)

    # if typ == "kladna":
    #     for cislo in cisla:
    #         if cislo > 0:
    #             vysledek.append(cislo)
    # elif typ == "zaporna":
    #     for cislo in cisla:
    #         if cislo < 0:
    #             vysledek.append(cislo)
    # elif typ == "suda":
    #     for cislo in cisla:
    #         if cislo % 2 == 0:
    #             vysledek.append(cislo)
    # elif typ == "licha":
    #     for cislo in cisla:
    #         if cislo % 2 != 0:
    #             vysledek.append(cislo)

    return vysledek


def test_filtruj_cisla():
    assert filtruj_cisla("kladna", [1, -2, 0, 5, -3]) == [1, 5]
    assert filtruj_cisla("suda", [1, 2, 3, 4, 5]) == [2, 4]
    assert filtruj_cisla("zaporna", [1, -2, 0, 5, -3]) == [-2, -3]
    assert filtruj_cisla("licha", [1, 2, 3, 4, 5]) == [1, 3, 5]
    # neexistující typ
    assert filtruj_cisla("xxx", [1, 2, 3]) == []