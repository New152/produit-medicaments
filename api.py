import requests

URL_API = "https://api.fda.gov/drug/label.json"


def premier_element(dictionnaire, cle, defaut="Inconnu"):
    valeur = dictionnaire.get(cle, [])
    if len(valeur) > 0:
        return valeur[0]
    return defaut


def extraire_medicament(item, nom_defaut="Inconnu"):
    info = item.get("openfda", {})

    usage = premier_element(item, "purpose", "")
    if usage == "":
        usage = premier_element(item, "indications_and_usage", "Non precise")
    if len(usage) > 160:
        usage = usage[:157] + "..."

    return {
        "marques": premier_element(info, "brand_name", nom_defaut),
        "nom_generique": premier_element(info, "generic_name", "Inconnu"),
        "fabricant": premier_element(info, "manufacturer_name", "Inconnu"),
        "voie": premier_element(info, "route", "Inconnue"),
        "usage": usage,
    }


def appeler_api(params):
    try:
        reponse = requests.get(URL_API, params=params, timeout=10)
    except requests.exceptions.RequestException:
        print("Pas de connexion au reseau ou serveur inaccessible.")
        return None

    if reponse.status_code == 404:
        print("Medicament introuvable dans openFDA.")
        return None

    if reponse.status_code != 200:
        print("Erreur serveur :", reponse.status_code)
        return None

    try:
        data = reponse.json()
    except ValueError:
        print("Reponse invalide recue de l'API.")
        return None

    return data.get("results", [])
    #api implementation
def chercher_medicament(nom):
    requete = f'openfda.brand_name:"{nom}" OR openfda.generic_name:"{nom}"'
    params = {"search": requete, "limit": 1}
    resultats = appeler_api(params)

    if not resultats:
        return None

    return extraire_medicament(resultats[0], nom)


def chercher_par_generique(nom_generique, limite=5):
    params = {"search": f'openfda.generic_name:"{nom_generique}"', "limit": limite}
    resultats = appeler_api(params)

    if not resultats:
        return []

    fiches = []
    for item in resultats:
        fiches.append(extraire_medicament(item, nom_generique))
    return fiches

