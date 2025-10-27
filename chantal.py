print("Quanti articoli vuoi inserire?")
numeroArticoli = int(input())
costoTotale = 0
spedizioneTotale = 0
for i in range(1, numeroArticoli + 1, 1):
    print("scrivi adesso le caratteristiche dell'articolo numero: " + str(i))
    print("scrivi il volume dell articolo numero: " + str(i))
    volume = float(input())
    print("scrivi la massa dell articolo numero: " + str(i))
    massa = float(input())
    if volume < 1 and massa < 5:
        costo = 5
    else:
        if volume < 10 and volume >= 1 and massa < 5:
            costo = 5 + volume
        else:
            if volume < 10 and volume >= 1 and massa >= 5 and massa < 27:
                costo = 5 + volume + 0.5 * massa
            else:
                costo = 10 + 2 * volume + 1.75 * massa
    costoTotale = costoTotale + costo
if costoTotale > 150:
    spedizioneTotale = 0
    print("il costo totale della spedizione è gratuito poichè sono verificate le condizioni maggiore di 150€, costo totale infatti è: " + str(costoTotale))
else:
    if costoTotale > 50:
        spedizioneTotale = 50
        print("il costo totale della spedizione è 50€ poichè sono verificate le condizioni maggiore di 50€, costo totale infatti è: " + str(costoTotale))
    else:
        spedizioneTotale = costoTotale
print("la spedizione totale è: " + str(spedizioneTotale))
