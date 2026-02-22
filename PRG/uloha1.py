studenti = {
   "Martin": [5,4,5],
   "Michal": [2,1,1],
   "Petr": [1,5,5]
}

def prospech():
    for jmeno in studenti:
        znamky_zaka = studenti[jmeno]

        prumer = sum(znamky_zaka) / len(znamky_zaka)
    
        if prumer <= 4.20:
            vysledek = "Prospěl"
        else:
            vysledek = "Neprospěl"
        
        print(f"{jmeno}: {vysledek} (průměr {prumer:.2f})")

prospech()
