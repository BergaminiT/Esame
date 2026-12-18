from flask import Flask, redirect, render_template, request, url_for

from calcolatrice import Calcolatrice

app = Flask(__name__)


class CalcolatriceWeb(Calcolatrice):
    # I metodi ereditati chiamano self.richiesta() anche nella versione web.
    def richiesta(self, divisore=False):
        n1 = int(request.form.get("n1", ""))
        n2 = int(request.form.get("n2", ""))

        # divisione() e resto() passano divisore=True.
        if divisore and n2 == 0:
            raise ZeroDivisionError("Il divisore non può essere zero.")

        return [n1, n2]


# Come nell'esercizio originale, lo storico è condiviso tra i visitatori.
calc = CalcolatriceWeb()


@app.route("/", methods=["GET", "POST"])
def home():
    risultato = None
    errore = None

    if request.method == "POST":
        operazione = request.form.get("operazione")

        try:
            if operazione == "somma":
                risultato = calc.somma()
            elif operazione == "sottrazione":
                risultato = calc.sottrazione()
            elif operazione == "moltiplicazione":
                risultato = calc.moltiplicazione()
            elif operazione == "divisione":
                risultato = calc.divisione()
            elif operazione == "resto":
                risultato = calc.resto()
            else:
                errore = "Operazione non valida."
        except ValueError:
            errore = "Inserisci due numeri interi validi."
        except ZeroDivisionError as exc:
            errore = str(exc)

    return render_template(
        "index.html",
        risultato=risultato,
        errore=errore,
        storico=calc.cronologia(),
    )


@app.post("/svuota-storico")
def svuota_storico():
    calc.storico.clear()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
