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