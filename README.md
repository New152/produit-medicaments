# Fiches Médicaments — openFDA

Application console en Python développée dans le cadre du **DS2 — ECUEF132 (Atelier de Programmation Python)**.
Elle interroge l'API gratuite **openFDA** pour récupérer des informations sur des médicaments, les enregistre localement dans un fichier JSON et permet de les consulter, rechercher, filtrer, analyser et exporter en CSV.

## API utilisée

- **Nom :** openFDA — Drug Label API (gratuite, sans clé API)
- **URL :** `https://api.fda.gov/drug/label.json`
- **Exemple de requête :** `https://api.fda.gov/drug/label.json?search=openfda.brand_name:Advil&limit=1`

> **Remarque :** la base openFDA est en **anglais** (ex. `Advil`, `Tylenol`, `tramadol`, `ibuprofen`, `aspirin`, `acetaminophen`). Les noms commerciaux français comme `Doliprane` renvoient une erreur `404`.

## Organisation du projet

| Fichier | Rôle |
| --- | --- |
| `api.py` | Appels HTTP vers openFDA (`chercher_medicament`, `chercher_par_generique`) et gestion des erreurs réseau / `404` |
| `donnees.py` | Chargement et sauvegarde dans `data.json`, export vers `medicaments.csv` |
| `produit.py` | Programme principal et menu interactif en console |
| `data.json` | Collection de médicaments enregistrée (5 fiches d'exemple) |
| `medicaments.csv` | Export tabulaire généré depuis `data.json` |
| `JOURNAL_DE_BORD.md` | Journal de bord de l'équipe (répartition, difficultés, choix techniques) |
| `DECLARATION_IA.md` | Déclaration d'usage de l'IA |

## Installation

Prérequis : **Python 3** et la bibliothèque `requests`.

```bash
pip install requests
```

## Utilisation

Lancer le programme depuis le dossier du projet :

```bash
python produit.py
```

## Fonctionnalités du menu

1. **Afficher les médicaments** enregistrés dans `data.json`.
2. **Ajouter un médicament (via API)** par nom de marque ou nom générique (avec vérification des doublons).
3. **Chercher par nom générique (via API)** et choisir une fiche parmi les résultats.
4. **Rechercher dans ma collection** locale (par marque, nom générique ou fabricant).
5. **Filtrer par voie d'administration** (ex. `ORAL`, `TOPICAL`).
6. **Statistiques** : nombre total de fiches, fabricants distincts, répartition par voie et par fabricant.
7. **Supprimer une fiche** de la collection.
8. **Exporter en CSV** dans `medicaments.csv`.
9. **Quitter** le programme proprement.

## Gestion des erreurs

Le programme est conçu pour ne pas planter dans les cas suivants :
- **Pas de connexion réseau ou délai dépassé** (`requests.exceptions.RequestException`).
- **Médicament introuvable ou faute de frappe** (statut HTTP `404`).
- **Erreur serveur** (statut différent de `200`) ou réponse JSON invalide.
- **Champs manquants dans la réponse de l'API** (utilisation de `.get()` et valeurs par défaut).
- **Fichier `data.json` absent au premier lancement** (`FileNotFoundError`) ou invalide (`json.JSONDecodeError`).
- **Saisie invalide** dans le menu ou les choix numériques (`ValueError` via `lire_nombre()`).

## Exemple de données (`data.json`)

```json
{
  "marque": "TYLENOL Extra Strength",
  "nom_generique": "ACETAMINOPHEN",
  "fabricant": "Kenvue Brands LLC",
  "voie": "ORAL",
  "usage": "Purpose Pain reliever/fever reducer"
}
```

## Équipe

- **[Prénom 1]** : module `donnees.py` (JSON / CSV)
- **[Prénom 2]** : module `api.py` (appels openFDA)
- **[Prénom 3]** : module `produit.py` (menu et fonctionnalités)
- **[Prénom 4]** : tests, documentation et suivi Git
