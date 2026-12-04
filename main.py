taches = []


def afficher_taches():
    if not taches:
        print("\nAucune tache pour le moment.")
        return
    print("\n--- Liste des taches ---")
    for i, tache in enumerate(taches, start=1):
        print(f"{i}. {tache['titre']} [{tache['statut']}]")


def ajouter_tache():
    titre = input("Titre de la tache : ").strip()
    if not titre:
        print("Titre vide, operation annulee.")
        return
    taches.append({"titre": titre, "statut": "À faire"})
    print("Tache ajoutee.")


def rechercher_tache():
    mot = input("Mot-cle a rechercher : ").strip().lower()
    resultats = [
        (i, t) for i, t in enumerate(taches, start=1) if mot in t["titre"].lower()
    ]
    if not resultats:
        print("Aucune tache correspondante.")
        return
    for i, tache in resultats:
        print(f"{i}. {tache['titre']} [{tache['statut']}]")


def demander_index():
    afficher_taches()
    if not taches:
        return None
    saisie = input("Numero de la tache : ").strip()
    if not saisie.isdigit():
        print("Numero invalide, entrez un chiffre.")
        return None
    idx = int(saisie) - 1
    if idx < 0 or idx >= len(taches):
        print("Ce numero de tache n'existe pas.")
        return None
    return idx


def modifier_tache():
    idx = demander_index()
    if idx is None:
        return
    nouveau_titre = input("Nouveau titre : ").strip()
    if not nouveau_titre:
        print("Titre vide, modification annulee.")
        return
    taches[idx]["titre"] = nouveau_titre
    print("Tache modifiee.")


def supprimer_tache():
    idx = demander_index()
    if idx is None:
        return
    conf = input(f"Confirmer la suppression de '{taches[idx]['titre']}' ? (o/n) : ").strip().lower()
    if conf == "o":
        taches.pop(idx)
        print("Tache supprimee.")
    else:
        print("Suppression annulee.")


def terminer_tache():
    idx = demander_index()
    if idx is None:
        return
    taches[idx]["statut"] = "Terminée"
    print("Tache marquee comme terminee.")


def menu():
    while True:
        print("\n=== GESTION DES TACHES V2 ===")
        print("1. Ajouter")
        print("2. Afficher")
        print("3. Rechercher")
        print("4. Modifier")
        print("5. Supprimer")
        print("6. Marquer comme terminee")
        print("7. Quitter")

        choix = input("Choix : ").strip()
        if choix == "1":
            ajouter_tache()
        elif choix == "2":
            afficher_taches()
        elif choix == "3":
            rechercher_tache()
        elif choix == "4":
            modifier_tache()
        elif choix == "5":
            supprimer_tache()
        elif choix == "6":
            terminer_tache()
        elif choix == "7":
            print("Fermeture du programme.")
            break
        else:
            print("Choix invalide.")


if __name__ == "__main__":
    menu()
