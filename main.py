from operator import itemgetter


def leggi_torneo(nome_file):
    infile = open(nome_file, 'r', encoding='utf-8')

    classifica = {}
    for line in infile:
        line = line.rstrip()
        campo = line.split(':')
        squadre = campo[0].split('-')
        punti = campo[1].split('-')

        if int(punti[0]) > int(punti[1]):
            punti_squadra1 = 3
            punti_squadra2 = 1
        if int(punti[0]) == int(punti[1]):
            punti_squadra1 = 2
            punti_squadra2 = 2
        else:
            punti_squadra1 = 1
            punti_squadra2 = 3

        # prima squadra
        aggiorna_classifica(classifica, squadre[0].strip(), punti_squadra1, int(punti[0]), int(punti[1]))
        # seconda squadra
        aggiorna_classifica(classifica, squadre[1].strip(), punti_squadra2, int(punti[1]), int(punti[0]))

    return classifica


def aggiorna_classifica(classifica, squadra, punti_squadra, PF, PS):
    if squadra in classifica:
        # record già presente, da aggiornare
        classifica[squadra]["partite"] += 1
        classifica[squadra]["punti"] += punti_squadra
        classifica[squadra]["PF"] += PF
        classifica[squadra]["PS"] += PS
        classifica[squadra]["Q"] = classifica[squadra]["PF"] / classifica[squadra]["PS"]

    else:
        # nuovo record da inserire la prima volta
        informazioni = {"partite": 1,
                        "punti": punti_squadra,
                        "PF": PF, "PS": PS,
                        "Q": PF / PS,
                        "squadra": squadra}
        classifica[squadra] = informazioni

    return


def stampa_classifica(classifica):
    for elemento in sorted(classifica.values(), key=itemgetter("punti", "Q", "squadra"), reverse=True):
        print(
            f"{elemento['squadra']:20} {elemento['partite']:5d} {elemento['punti']:5d} {elemento['Q']:5.2f} {elemento['PF']:5d} {elemento['PS']:5d}")


def main():
    file = 'torneo.txt'
    try:
        classifica = leggi_torneo(file)
    except FileNotFoundError:
        print('file non trovato')
        classifica = leggi_torneo(file)
    stampa_classifica(classifica)


main()
