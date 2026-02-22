zustatek = 0
transakce = []

def vyber(aktualni_zustatek):
    y = int(input("Kolik chcete vybrat: "))
    
    if y > aktualni_zustatek:
        print("Nedostatek financí.\n")
        return aktualni_zustatek  
    else:
        aktualni_zustatek -= y
        transakce.append(f"-{y}")
        print(f"Váš nový zůstatek je: {aktualni_zustatek}\n")
        return aktualni_zustatek  

def vklad(aktualni_zustatek):
    y = int(input("Zadejte kolik chcete vložit: "))
    aktualni_zustatek += y
    transakce.append(f"+{y}")

    print(f"Váš nový zůstatek je: {aktualni_zustatek}\n")
    return aktualni_zustatek

while True:
    x = int(input("Pokud chcete udělat vklad zadejte 1, pro výběr 2, pro historii transakcí 3, pro ukončení programu 4: "))

    if x == 1:
        zustatek = vklad(zustatek)
        
    elif x == 2:
        zustatek = vyber(zustatek)

    elif x == 3:
        print(transakce)

    elif x == 4:
        print(f"Konečný zůstatek: {zustatek}. Program se ukončuje.")
        break 
        
    else:
        print("Neplatná volba, zkuste to znovu.\n")