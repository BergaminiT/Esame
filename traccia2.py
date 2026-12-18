from calcolatrice import Calcolatrice

c = Calcolatrice()


print(
        "Calcolatrice\n"
        "1-SOMMA\n"
        "2-SOTTRAZIONE\n"
        "3-MOLTIPLICAZIONE\n"
        "4-DIVISIONE\n"
        "5-RESTO\n"
        "6-STORICO\n"
        "7-EXIT\n"
    )
while True:
    spot = input("Operazione desiderata: ").strip()

    if len(spot) != 1 or not ("1" <= spot <= "7"):
        print("Errore: scegliere un'opzione da 1 a 7.")
        continue
    elif spot == "1":
        print(c.somma())
    elif spot == "2":
        print(c.sottrazione())
    elif spot == "3":
        print(c.moltiplicazione())
    elif spot == "4":
        print(c.divisione())
    elif spot == "5":
        print(c.resto())
    elif spot == "6":
        print(c.cronologia())
    elif spot == "7":
        break
