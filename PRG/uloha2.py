seznam_knih = []
nejdelsi_nazev = ""
nejvice_stran = 0

while True:
    nazev = input("Zadej název knihy (nebo napiš 'konec'): ")
    
    if nazev == "konec":
        break
        
    strany = int(input("Zadej počet stran: "))
    
    if strany < 200:
        print(f"Kniha '{nazev}' je krátká.")
    else:
        print(f"Kniha '{nazev}' je dlouhá.")
        
    seznam_knih.append(f"{nazev} ({strany} stran)")
    
    if strany > nejvice_stran:
        nejvice_stran = strany
        nejdelsi_nazev = nazev

print("SEZNAM VŠECH KNIH")
for kniha in seznam_knih:
    print(kniha)

if nejvice_stran > 0:
    print("NEJDELŠÍ KNIHA")
    print(f"Nejdelší je '{nejdelsi_nazev}', má {nejvice_stran} stran.")