n = 4
cisla = [5, 2, 4, 1]

def insertion_sort(cisla, n):
# prochazi seznam od druheho cisla
    for i in range(1, n):
# ulozi cislo a jeho pozici
        klic = cisla[i]
        pozice = i

# prochazi predchozi cisla odzadu
        for j in range(i - 1, -1, -1):
# pokud je cislo vetsi nez klic
            if cisla[j] > klic:
# posune cislo doprava
                cisla[j + 1] = cisla[j]
                pozice = j
            else:
# ukonci vnitrni cyklus
                break

# vlozi klic na spravne misto
        cisla[pozice] = klic

# vrati serazeny seznam
    return cisla

# vypise vysledek
print(insertion_sort(cisla, n))