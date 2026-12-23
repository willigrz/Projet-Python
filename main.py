# TP CN3 GitHub - Calculateur de moyenne
def calculer_moyenne(notes):
    return sum(notes) / len(notes)

def obtenir_mention(moyenne):
    if moyenne < 10:
        return "Insuffisant"
    if moyenne < 12:
        return "Passable"
    if moyenne < 14:
        return "Assez bien"
    if moyenne < 16:
        return "Bien"
    return "Très bien"

texte = input("Entre tes notes séparées par des espaces (ex: 12 15 9) : ")
notes = [float(x.replace(",", ".")) for x in texte.split()]

moyenne = calculer_moyenne(notes)
mention = obtenir_mention(moyenne)
print(f"Moyenne : {moyenne:.2f}/20 - Mention : {mention}")
print("Fin du Programme)