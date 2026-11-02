import random

cisla = [5, 2, 9, 1, 5, 6]

def selection_sort(cisla, n):
    novy_seznam = list(cisla)
    n = len(novy_seznam)
    
    for i in range(n-1):
        for j in range(0, n - i - 1):
            if novy_seznam[j] < novy_seznam[j + 1]:
                novy_seznam[j]
                
    return novy_seznam

puvodni_data = [5, 2, 9, 1, 5, 6]
vysledek = (puvodni_data)

print("Původní seznam:", puvodni_data)  
print("Seřazený seznam:", vysledek)     



    


 


     