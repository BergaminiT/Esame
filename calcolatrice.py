class Calcolatrice:
    def __init__(self):
        self.storico = []

    def leggi_intero(self, messaggio):
        while True:
            valore = input(messaggio).strip()
            try:
                return int(valore)
            except ValueError:
                print("Errore: inserisci un numero intero valido.")

    def richiesta(self, divisore=False):
        n1 = self.leggi_intero("Inserire il primo numero: ")

        while True:
            n2 = self.leggi_intero("Inserire il secondo numero: ")
            if divisore and n2 == 0:
                print("Errore: non è possibile dividere per zero.")
                continue
            break

        return [n1, n2]

    def somma(self):
        numeri = self.richiesta()
        risultato = numeri[0] + numeri[1]
        self.storico.append(risultato)
        return risultato

    def sottrazione(self):
        numeri = self.richiesta()
        risultato = numeri[0] - numeri[1]
        self.storico.append(risultato)
        return risultato

    def moltiplicazione(self):
        numeri = self.richiesta()
        risultato = numeri[0] * numeri[1]
        self.storico.append(risultato)
        return risultato

    def divisione(self):
        numeri = self.richiesta(divisore=True)
        risultato = numeri[0] / numeri[1]
        self.storico.append(risultato)
        return risultato

    def resto(self):
        numeri = self.richiesta(divisore=True)
        risultato = numeri[0] % numeri[1]
        self.storico.append(risultato)
        return risultato

    def cronologia(self):
        return self.storico
