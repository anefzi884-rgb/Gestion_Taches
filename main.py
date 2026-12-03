
taches = []

def ajouter():
    titre = input("Titre de la tâche : ")
    taches.append({"titre": titre, "terminee": False})
    print("Tâche ajoutée !")

def afficher():
    if not taches:
        print("Aucune tâche.")
        return
    for i, t in enumerate(taches):
        statut = "Terminée" if t["terminee"] else "À faire"
        print(f"{i + 1}. {t['titre']} - {statut}")

def rechercher():
    mot = input("Mot à rechercher : ").lower()
    trouve = False
    for t in taches:
        if mot in t["titre"].lower():
            print(t["titre"])
            trouve = True
    if not trouve:
        print("Tâche introuvable.")

def modifier():
    afficher()
    try:
        n = int(input("Numéro à modifier : "))
        if 1 <= n <= len(taches):
            taches[n-1]["titre"] = input("Nouveau titre : ")
            print("Tâche modifiée !")
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Veuillez saisir un nombre.")

def supprimer():
    afficher()
    try:
        n = int(input("Numéro à supprimer : "))
        if 1 <= n <= len(taches):
            confirmation = input("Confirmer (o/n) ? ")
            if confirmation.lower() == "o":
                taches.pop(n-1)
                print("Tâche supprimée !")
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Veuillez saisir un nombre.")

def terminer():
    afficher()
    try:
        n = int(input("Numéro de la tâche terminée : "))
        if 1 <= n <= len(taches):
            taches[n-1]["terminee"] = True
            print("Tâche terminée !")
        else:
            print("Numéro invalide.")
    except ValueError:
        print("Veuillez saisir un nombre.")

def menu():
    while True:
        print("\n===== GESTION DES TACHES =====")
        print("1. Ajouter")
        print("2. Afficher")
        print("3. Rechercher")
        print("4. Modifier")
        print("5. Supprimer")
        print("6. Terminer une tâche")
        print("7. Quitter")

        choix = input("Votre choix : ")

        if choix == "1":
            ajouter()
        elif choix == "2":
            afficher()
        elif choix == "3":
            rechercher()
        elif choix == "4":
            modifier()
        elif choix == "5":
            supprimer()
        elif choix == "6":
            terminer()
        elif choix == "7":
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")

menu()

