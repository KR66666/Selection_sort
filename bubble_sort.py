n = 5
cisla = [8, 3, 5, 1, 9]

def bubble_sort(cisla, n):
    # prochazi seznam
    for i in range(n - 1):
        # porovnava sousedni cisla
        for j in range(n - i - 1):
            # pokud je leve cislo vetsi
            if cisla[j] > cisla[j + 1]:
                # prohodi cisla
                pomocna = cisla[j]
                cisla[j] = cisla[j + 1]
                cisla[j + 1] = pomocna

    # vrati serazena cisla
    return cisla

# vypise vysledek
print(bubble_sort(cisla, n))


 


     