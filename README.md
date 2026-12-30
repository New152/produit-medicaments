# Fiches Médicaments — openFDA

Application console en Python qui interroge l'API gratuite **openFDA**, enregistre des fiches de médicaments dans `data.json`, puis permet de les afficher, rechercher, filtrer, analyser et exporter au format CSV.



---

## Sommaire

- [Aperçu](#aperçu)
- [Prérequis](#prérequis)
- [Installation](#installation)
- [Lancement](#lancement)
- [Fonctionnalités](#fonctionnalités)
- [API utilisée](#api-utilisée)
- [Organisation des fichiers](#organisation-des-fichiers)
- [Format des données](#format-des-données)
- [Gestion des erreurs](#gestion-des-erreurs)
- [Équipe](#équipe)
- [Pistes d'amélioration](#pistes-damélioration)

---

## Aperçu

L'utilisateur lance un menu interactif en console. Il peut ajouter un médicament en le recherchant sur openFDA (par marque ou par nom générique), consulter sa collection locale, la filtrer par voie d'administration, afficher des statistiques et exporter le tout en CSV lisible dans Excel.

```text
=== Fiches Medicaments (openFDA) ===
1) Afficher les medicaments
2) Ajouter un medicament (via API)
3) Chercher par nom generique (via API)
4) Rechercher dans ma collection
5) Filtrer par voie d'administration
6) Statistiques
7) Supprimer une fiche
8) Exporter en CSV
9) Quitter
```

## Prérequis

- **Python 3.8+** (testé avec Python 3.11)
- Connexion Internet pour les options 2 et 3 (appels à openFDA)
- `requests` (seule dépendance externe)


Aucune clé API n'est nécessaire : l'endpoint `drug/label` d'openFDA est public.

> Limites openFDA sans clé : environ 240 requêtes/minute et 1 000 requêtes/jour par adresse IP.


## Installation

```bash
pip install requests
```

## Lancement

```bash
python produit.py
```

Au démarrage, le programme charge les fiches existantes depuis `data.json`. Si le fichier est absent, la collection démarre vide et sera créée au premier ajout.

## Fonctionnalités

1. **Afficher** les médicaments enregistrés (marque, générique, fabricant, voie, usage).
2. **Ajouter un médicament via openFDA** — recherche par marque ou nom générique, anti-doublon sur la marque.
3. **Chercher par nom générique** — récupère jusqu'à 5 fiches et laisse l'utilisateur choisir laquelle ajouter.
4. **Rechercher dans la collection locale** — mot-clé sur la marque, le générique ou le fabricant.
5. **Filtrer par voie d'administration** — ex. `ORAL`, `TOPICAL`, `INTRAVENOUS`.
6. **Statistiques** — total des fiches, nombre de fabricants distincts, répartition par voie et par fabricant.
7. **Supprimer** une fiche (avec sauvegarde immédiate).
8. **Exporter en CSV** — génère `medicaments.csv` depuis la collection courante.
9. **Quitter** proprement.

## API utilisée

**openFDA — Drug Label API** (gratuite, sans clé)

```text
https://api.fda.gov/drug/label.json
```

Requêtes envoyées :

| Fonction | Paramètres | Description |
|---|---|---|
| `chercher_medicament(nom)` | `search=openfda.brand_name:"..." OR openfda.generic_name:"..."`, `limit=1` | Récupère la première fiche correspondante |
| `chercher_par_generique(nom)` | `search=openfda.generic_name:"..."`, `limit=5` | Récupère jusqu'à 5 fiches du même générique |

Champs extraits de chaque résultat : `brand_name` (marque), `generic_name` (nom générique), `manufacturer_name` (fabricant), `route` (voie), `purpose` / `indications_and_usage` (usage, tronqué à 160 caractères).

> **Important :** la base openFDA est en **anglais**. Les noms commerciaux français comme `Doliprane` ou `Efferalgan` ne sont pas présents ; il faut chercher par nom générique en anglais (ex. le paracétamol est référencé sous `acetaminophen` ; on peut aussi chercher `ibuprofen` ou `tramadol`).


## Organisation des fichiers

```text
├── produit.py        # menu et fonctionnalités
├── api.py            # appels openFDA
├── donnees.py        # JSON / CSV
├── data.json         # créé au premier ajout
├── medicaments.csv   # créé par l'export
└── README.md
```

Rôle de chaque module :

- **`donnees.py`** — `charger()`, `sauvegarder(medicaments)`, `exporter_csv(medicaments)`. Aucun appel réseau, aucun affichage de menu.
- **`api.py`** — `chercher_medicament(nom)`, `chercher_par_generique(nom, limite=5)`, `appeler_api(params)`. Gère le timeout, le statut 404, les autres erreurs HTTP, le JSON invalide et les champs manquants via `premier_element()` / `extraire_medicament()`.
- **`produit.py`** — le menu `while True`, la saisie utilisateur (`lire_nombre()`), l'affichage (`afficher_fiche()`, `afficher_medicaments()`) et chaque fonctionnalité (ajout, recherche, filtre, stats, suppression, export).

Sens des dépendances : `produit.py` → `api.py` et `donnees.py`. Les deux feuilles ne s'importent pas entre elles.

## Format des données

Chaque fiche dans `data.json` est un objet à 5 champs :

```json
{
  "marque": "TYLENOL Extra Strength",
  "nom_generique": "ACETAMINOPHEN",
  "fabricant": "Kenvue Brands LLC",
  "voie": "ORAL",
  "usage": "Purpose Pain reliever/fever reducer"
}
```

`data.json` est écrit avec `ensure_ascii=False` et `indent=2` : les caractères non ASCII sont conservés et le fichier reste lisible à la main. `medicaments.csv` reprend exactement les mêmes 5 colonnes, dans le même ordre.


## Gestion des erreurs

`api.py` gère le timeout, le statut 404, les autres erreurs HTTP, le JSON invalide et les champs manquants dans les réponses.

## Équipe

- **Hiba Abdlwehid** — `donnees.py` (JSON / CSV)
- **Mariem Bdiri** — `api.py` (openFDA)
- **Nasredine hichri** — `produit.py` (menu et fonctionnalités)
- **Molka** — tests, `README.md` et documentation


## Pistes d'amélioration

- Interface graphique simple (Tkinter) ou mini page web locale.
- Champ personnel par fiche (notes, posologie, date de péremption).
- Recherche multi-API pour supporter les noms commerciaux français (BDPM, via `data.gouv.fr`).
- Cache local des réponses openFDA pour économiser le quota de requêtes.
- Tests unitaires (`pytest`) sur `extraire_medicament()` et `deja_present()`.

