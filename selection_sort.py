n = 5
cisla = [8, 3, 5, 1, 9]

def selection_sort(cisla, n):
# prochazi seznam
    for i in range(n - 1):
# nastavi pozici nejmensiho cisla
        m = i

# hleda nejmensi cislo
        for j in range(i + 1, n):
# pokud najde mensi cislo
            if cisla[j] < cisla[m]:
# ulozi jeho pozici
                m = j

# prohodi cisla
        pomocna = cisla[i]
        cisla[i] = cisla[m]
        cisla[m] = pomocna

# vrati serazena cisla
    return cisla

# vypise vysledek
print(selection_sort(cisla, n))