# reeftech-catalog
> <a href="https://elwinmage.github.io/elwintech/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Fait partie d'[**ElwinTech**](https://elwinmage.github.io/elwintech/) — toute la maison dans Home Assistant, avec sa vue 3D animée : bâtiment, eau, aquarium, entretien et infrastructure.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reeftech-catalog.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/reeftech-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/reeftech-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/blob/main/LICENSE.md)

**Langues disponibles :**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

Catalogue de données de l'écosystème ReefTech : les équipements non connectés avec leurs
tâches d'entretien, les suppléments de dosage, les paramètres de référence et les tests d'eau. Ajouter un modèle de chauffage ou un nouveau
supplément, c'est une pull request ici, pas une nouvelle version des intégrations ou
des cartes.

| Section | Contenu | Téléchargée par | Affichée par |
|---|---|---|---|
| `equipment` | bibliothèque de tâches, catégories d'équipement (image générique et tâches), modèles d'équipement | [reef_maintenance](https://github.com/Elwinmage/ha-reef-maintenance-component) (périmètre `aquarium`), [maintenance_hub](https://github.com/Elwinmage/ha-maintenance-hub) (tous les périmètres) | ha-reef-card (prises RSPower, vue d'entretien), carte du maintenance hub |
| `supplements` | suppléments, visuels des flacons, données de dosage | [redsea](https://github.com/Elwinmage/ha-reefbeat-component) | ha-reef-card (ReefDose) |
| `parameters` | paramètres de l'eau : unité, plage de référence et, pour ceux que ReefDose peut réguler, les données `regulation` (tolérance, correction quotidienne maximale, pas) | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component) | ha-reef-card (paramètres récifaux, ReefDose) |
| `water_tests` | kits de test d'eau et testeurs électroniques, avec les tables de conversion de leurs titrages et les pastilles de leurs cartes de couleurs | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component), [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter-firmware) | ha-reef-card (ReefDose) |

Les cartes n'accèdent jamais au réseau : les intégrations téléchargent les versions, les
vérifient, les conservent sous `<config>` et les servent en local, avec un
instantané embarqué pour leur premier démarrage et pour les installations hors ligne. Le côté intégration
est écrit une seule fois dans [`client/`](../../client) et copié dans chaque intégration par
`scripts/sync_client.py`. Voir [doc/consumers.md](../../doc/consumers.md).

## Organisation

```
schema/                         JSON schemas (2020-12)
equipment/
  tasks/<task_id>.json          maintenance task templates
  categories/<category_id>/
    category.json               name, scopes, icon, default tasks
    image.webp                  generic visual (optional)
    thumb.webp                  small visual for lists (optional)
  items/<item_id>/
    item.json                   category, brand, model, power, task overrides
    image.webp / thumb.webp     (optional, category visual otherwise)
supplements/
  items/<supplement_id>/
    supplement.json             kind, colour, dosing data
    image.webp / thumb.webp     bottle visual (optional, generic bottle otherwise)
water_tests/
  items/<water_test_id>/
    water_test.json             brand, name, tests (parameter, method, table)
    image.webp / thumb.webp     product visual (optional)
scripts/                        validate.py, make_release.py, sync_client.py
client/                         catalog client copied into the integrations
```

Un nom de fichier ou de dossier est l'identifiant de l'entrée. Les identifiants sont **stables** : les
configurations des utilisateurs y font référence, une entrée n'est donc jamais renommée, seulement supprimée.

## Paramètres

Un paramètre a une `unit` d'affichage, une plage de référence `range` (`min`, `low`, `optimal`,
`high`, `max`) et, quand ReefDose peut le réguler, un bloc `regulation` dans cette
unité : `tolerance` (écart à la cible en dessous duquel rien n'est corrigé),
`max_rate` (correction maximale par jour) et `step`. La cible par défaut est
`range.optimal` ; un paramètre sans `regulation` n'est pas proposé à la
régulation. Les oligo-éléments sont en ppb (iode, fer).

## Tests d'eau

Une entrée est un produit (un kit, un testeur électronique) qui mesure un `parameter`
du catalogue des paramètres, dans l'unité de ce paramètre (un seul test, conservé dans
la liste `tests` pour le format). Un kit qui teste plusieurs paramètres donne une
entrée par paramètre ; deux plages du même paramètre donnent deux entrées.

- `method: direct` : la valeur se lit (testeur, nuancier). Une `range`
  facultative indique ce que le test sait lire.
- `reaction_time_s` (facultatif) : secondes à attendre entre le dernier réactif
  et la lecture, d'après la notice du kit. Les lecteurs de couleur s'en servent
  pour leurs minuteries de réaction.
- `method: titration` : l'utilisateur compte le réactif utilisé (`ml` ou `drops`) et
  la `table` du fabricant (points `amount -> value`) le convertit en valeur ;
  entre deux points la valeur est interpolée linéairement, hors de la table
  rien n'est extrapolé. La plage lisible vient de la table.
- Les tables viennent des notices des fabricants ; `verified: true` exige une `source`.
  Un test non vérifié reste utilisable : la carte affiche un avertissement indiquant que sa table n'a
  pas été vérifiée.

```json
{
  "brand": "Red Sea",
  "name": "Reef Foundation Test Kit",
  "tests": [
    {
      "parameter": "kh",
      "unit": "dkh",
      "method": "titration",
      "table": {
        "amount_unit": "ml",
        "points": [{"amount": 0.5, "value": 12}, {"amount": 1, "value": 6}]
      }
    }
  ],
  "verified": false
}
```

`client/catalog_conversion.py` fait la conversion pour les consommateurs.

## Équipements

- Les **périmètres** (`aquarium`, `pool`, `home`) disent où vit un équipement.
  reef_maintenance garde les entrées `aquarium`, maintenance_hub les garde toutes.
- Une **catégorie** se suffit à elle-même : un équipement rattaché à « chauffage » reçoit déjà
  un visuel et les tâches habituelles d'un chauffage. Un **modèle** ne fait que l'affiner (visuel propre,
  puissance nominale, autres intervalles).
- Les **tâches** sont des gabarits partagés (`equipment/tasks/`) qui portent les noms et les
  descriptions dans toutes les langues. Les catégories et les modèles y font référence et peuvent
  surcharger `schedule` et `regulatory`. Un modèle garde les tâches de sa catégorie sauf si
  `inherit_maintenance` vaut `false`.
- Les **périodicités** sont soit `interval` (unité `days`/`weeks`/`months`/`years`,
  avec une valeur par défaut et les bornes entre lesquelles l'utilisateur peut choisir), soit `seasonal`
  (date d'ancrage annuelle, tâche due `window_days` avant celle-ci).

```json
{
  "category": "heater",
  "brand": "Eheim",
  "model": "thermocontrol 200",
  "power_w": 200,
  "maintenance": [
    { "task": "heater_clean", "schedule": { "type": "interval", "unit": "months", "every": { "default": 6, "min": 3, "max": 12 } } }
  ]
}
```

## Suppléments

Les 95 suppléments de ha-reef-card (12 marques, avec les visuels de leurs flacons) vivent
ici ; la carte ne les embarque plus.

- `uid` : uid du cloud Red Sea (la carte et redsea retrouvent les suppléments grâce à lui) ;
  `fullname` : `<marque> - <nom>` tel que le connaît la bibliothèque ReefBeat. Les deux sont
  uniques et ne changent jamais.
- `name` est le nom du produit tel qu'imprimé (non traduit) ; `display_name` et
  `short_name` sont les libellés de la tête de dosage et du visuel du flacon.
- `sizes` : tailles de flacon en mL proposées pour le volume du contenant.
- `kind` : `kh`, `ca`, `mg`, `trace`, `nutrient`, `food`, `bundle`, `brine`,
  `other`.
- `bundle` (type `bundle` uniquement) : ses composants, chacun étant un autre supplément du
  catalogue, avec un emplacement et un ratio de dosage par rapport au composant 1 (Red Sea ReefCare).
- `effects` : hausse d'un paramètre pour **1 mL dans 100 L**, utilisée par la proposition
  automatique de dose. Les valeurs hors de bornes plausibles sont rejetées par les contrôles.
- `verified` : données de dosage vérifiées auprès du fabricant, avec une `source`.
  Les effets non vérifiés ne servent jamais aux propositions automatiques.
- `brine` (saumure maison) est le seul type à avoir `concentration_g_l` et le seul
  autorisé à piloter la régulation de la salinité (`"regulation": ["salinity"]`) ; sa
  hausse se calcule à partir de la concentration, il n'a donc pas d'`effects`.

## Versions

*Actions → Release* publie une section ou les deux (`all`, par défaut), avec
une version du type `2026.11.0`. Chaque section garde ses propres versions ; avec `all`, une
section sans changement depuis sa version précédente est ignorée.
`min_integration` prend une seule liste pour les deux sections (`redsea=2.1.0
reef_maintenance=0.3.0`), chaque section gardant ses propres consommateurs.

- `<section>-<version>` : les archives des entrées qui ont changé, le manifeste
  et les notes. Les entrées inchangées continuent de pointer vers la version qui les a construites,
  si bien que les intégrations ne téléchargent que ce qui a changé. **Ne jamais supprimer une version
  numérotée.**
- `<section>-latest` : uniquement le `manifest.json` courant, à une URL fixe.

Chaque version porte aussi `schema.zip` : les schémas JSON de la section (des données
uniquement, jamais de code), référencés par l'enregistrement `schema` du manifeste. Les outils qui
modifient le catalogue vérifient leurs brouillons avec les schémas de la version que les
intégrations ont installée ; les intégrations qui lisent les entrées l'ignorent.

Après une version, lancer `sync_client.py` pour que la prochaine version de chaque
intégration embarque un instantané à jour.

Le manifeste donne, pour chaque entrée, son type, ses périmètres, son archive, son sha256, sa taille et la
version qui l'a modifiée en dernier, ainsi que la plus ancienne version de chaque intégration capable
de lire la section (`min_integration`).

## Contrôles

```
pip install -r requirements.txt
pre-commit install                  # same checks as the CI, before each commit
python scripts/validate.py          # errors fail, warnings are listed
python scripts/validate.py --strict # warnings fail too
python scripts/readme_catalog.py    # refresh the lists of the READMEs (the CI does it after a merge)
pytest --cov=scripts --cov=client
python scripts/sync_client.py --base .. [--check]  # refresh the integrations' copies
```

Les avertissements signalent les traductions manquantes des tâches et des équipements (`en` est
obligatoire, `fr de es it pl pt` attendues), les visuels manquants et les données de dosage
non vérifiées. Voir
[CONTRIBUTING.md](../../CONTRIBUTING.md) pour ajouter une entrée.

## Contenu du catalogue

Les listes ci-dessous sont écrites par `scripts/readme_catalog.py` à partir du catalogue
lui-même. Le workflow *README lists* les rafraîchit après chaque fusion sur `main`,
une pull request n'ajoute donc que le dossier de son entrée.

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Catégories d'équipement</b> (43)</summary>

|  | Id | Catégorie | Périmètres | Tâches par défaut |
|---|---|---|---|---|
|  | `air_conditioner` | Climatisation | home | Nettoyer les filtres des unités intérieures, Nettoyer et désinfecter les échangeurs intérieurs, Nettoyer l'unité extérieure, Vérifier l'écoulement des condensats, Remplacer les piles des télécommandes, Entretien par un professionnel (PAC / clim 4 à 70 kW), Contrôle d'étanchéité du fluide frigorigène |
|  | `aquarium` | Aquarium (routine) | aquarium | Changement d'eau, Nettoyer les vitres, Analyse ICP / test eau labo, Remplacer les filtres RO/DI, Nettoyer le bac décanteur, Siphonner le sable |
|  | `ato_pump` | Pompe d'osmolation | aquarium | Nettoyage du capteur de niveau, Nettoyage de la pompe |
|  | `boiler` | Chaudière | home | Entretien de la chaudière, Ramonage, Vérifier la pression du circuit, Contrôler le vase d'expansion |
|  | `chiller` | Groupe froid | aquarium | Nettoyage du condenseur |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | `circulation_pump` | Pompe de brassage | aquarium | Nettoyage de la pompe, Nettoyer le support magnétique et la fixation, Détartrer la pompe, Remplacer le kit de pièces d'usure |
|  | `co_detector` | Détecteur de monoxyde de carbone | home | Tester le détecteur de CO |
|  | `dishwasher` | Lave-vaisselle | home | Lave-vaisselle : nettoyer le filtre |
|  | `dryer` | Sèche-linge | home | Sèche-linge : nettoyer le condenseur |
|  | `electrical_panel` | Tableau électrique | home | Tester le disjoncteur différentiel |
|  | `fan` | Ventilateur | aquarium | Nettoyage du ventilateur |
|  | `fireplace` | Cheminée ou poêle | home | Ramonage |
|  | `fridge` | Réfrigérateur | home | Réfrigérateur : dégivrer et nettoyer la grille arrière, Réfrigérateur : remplacer le filtre à eau |
|  | `heat_pump` | Pompe à chaleur | home | Nettoyage de l'évaporateur, PAC : nettoyer l'unité extérieure, PAC : nettoyer le filtre du circuit, Vérifier la pression du circuit, Entretien par un professionnel (PAC / clim 4 à 70 kW), Contrôle d'étanchéité du fluide frigorigène |
| <img src="../../equipment/categories/heater/thumb.webp" width="48" alt=""> | `heater` | Chauffage | aquarium | Inspection visuelle, Test du chauffage, Nettoyage du chauffage |
|  | `heating_circuit` | Circuit de chauffage central | home | Purger les radiateurs, Vérifier la pression du circuit, Nettoyer le pot à boues (filtre magnétique), Contrôler le vase d'expansion, Désembouage du circuit, Remplacer les piles des thermostats et des têtes connectées |
|  | `house_exterior` | Extérieur de la maison | home | Nettoyer les gouttières |
|  | `irrigation` | Arrosage | home | Arrosage : nettoyer le pré-filtre, Arrosage : purger avant le gel, Arrosage : remise en service, Arrosage : remplacer les piles du programmateur |
| <img src="../../equipment/categories/light/thumb.webp" width="48" alt=""> | `light` | Lumière | aquarium |  |
|  | `other` | Autre équipement | aquarium, pool, home | Inspection visuelle |
|  | `pellet_stove` | Poêle à granulés ou à bois | home | Poêle à granulés : vider le cendrier, nettoyer le creuset, Ramonage, Entretien de la chaudière |
|  | `pool_basin` | Bassin | pool | Hivernage de la piscine, Remise en route de la piscine, Vider les paniers de skimmer, Nettoyer la ligne d'eau, Analyse complète de l'eau (TAC, TH, stabilisant) |
|  | `pool_cover` | Volet ou bâche de piscine | pool | Nettoyer le volet ou la bâche |
|  | `pool_dosing` | Traitement de l'eau de piscine | pool | Nettoyer la sonde pH, Étalonner la sonde pH, Nettoyer la sonde Redox (ORP), Étalonner la sonde Redox (ORP), Nettoyer la sonde EC (conductivité), Étalonner la sonde EC (conductivité), Remplacer la crépine de la pompe doseuse, Remplacer le tube péristaltique |
|  | `pool_filter` | Filtre de piscine | pool | Contre-lavage du filtre, Remplacer le sable du filtre, Remplacer le verre filtrant |
|  | `pool_filter_cartridge` | Filtre de piscine à cartouche | pool | Nettoyer la cartouche du filtre, Vérifier le joint et le couvercle du pré-filtre |
|  | `pool_heat_pump` | Pompe à chaleur de piscine | pool | Nettoyage de l'évaporateur, Vérifier l'écoulement des condensats, Contrôler le débit et le réglage du by-pass, Vérifier les raccords, les fuites et le contacteur de débit, Vidanger l'échangeur avant l'hiver, Mettre la housse d'hivernage, Contrôle par un professionnel (fluide, électrique) |
|  | `pool_pump` | Pompe de filtration | pool | Panier de préfiltre, Vérifier le joint et le couvercle du pré-filtre |
|  | `pool_robot` | Robot de piscine | pool | Robot : nettoyer le filtre, Robot : vérifier les brosses et les chenilles |
|  | `pool_salt_chlorinator` | Électrolyseur au sel | pool | Détartrer la cellule de l'électrolyseur, Remplacer la cellule de l'électrolyseur |
|  | `range_hood` | Hotte de cuisine | home | Hotte : nettoyer le filtre à graisse, Hotte : remplacer le filtre charbon |
|  | `reactor` | Réacteur | aquarium | Remplacement du média, Nettoyage de la pompe |
|  | `return_pump` | Pompe de remontée | aquarium | Nettoyer la crépine d'aspiration, Nettoyage de la pompe, Détartrer la pompe, Remplacer le kit de pièces d'usure |
|  | `robot_mower` | Tondeuse robot | home | Tondeuse robot : changer les lames, Tondeuse robot : hivernage |
| <img src="../../equipment/categories/skimmer/thumb.webp" width="48" alt=""> | `skimmer` | Écumeur | aquarium | Nettoyer le gobelet, Nettoyer le venturi et le tuyau d'air, Nettoyer le rotor à aiguilles, Détartrer le corps de l'écumeur, Remplacer le kit de pièces d'usure |
|  | `smoke_detector` | Détecteur de fumée | home | Tester les détecteurs de fumée, Remplacer les piles des détecteurs de fumée, Remplacer le détecteur de fumée |
| <img src="../../equipment/categories/uv_sterilizer/thumb.webp" width="48" alt=""> | `uv_sterilizer` | Stérilisateur UV | aquarium, pool | Remplacement de la lampe UV, Nettoyage de la gaine quartz |
|  | `ventilation` | VMC | home | Nettoyage des bouches |
|  | `ventilation_dual_flow` | VMC double flux | home | Nettoyage des bouches, Filtres de VMC |
|  | `washing_machine` | Lave-linge | home | Lave-linge : nettoyer le filtre de vidange, cycle d'entretien |
|  | `water_filter` | Filtre d'arrivée d'eau | home | Remplacer la cartouche du filtre d'arrivée d'eau |
|  | `water_heater` | Ballon d'eau chaude | home | Ballon d'eau chaude : manœuvrer le groupe de sécurité, Ballon d'eau chaude : détartrage et anode |
|  | `water_softener` | Adoucisseur | home | Sel de l'adoucisseur, Entretien de l'adoucisseur |

</details>

<details>
<summary><b>Modèles d'équipement</b> (7, par catégorie et par marque)</summary>

<details>
<summary><b>Chauffage</b> (2)</summary>

<details>
<summary>Eheim (2)</summary>

|  | Modèle | Puissance | Tâches |
|---|---|---|---|
| <img src="../../equipment/items/eheim-thermocontrol-200/thumb.webp" width="48" alt=""> | thermocontrol 200 | 200 W | Inspection visuelle, Test du chauffage, Nettoyage du chauffage |
| <img src="../../equipment/items/eheim-thermocontrol-300/thumb.webp" width="48" alt=""> | thermocontrol 300 | 300 W | Inspection visuelle, Test du chauffage, Nettoyage du chauffage |

</details>

</details>

<details>
<summary><b>Pompe de brassage</b> (4)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modèle | Puissance | Tâches |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | SLW / MLW / SCP / SOW |  | Nettoyage de la pompe, Nettoyer le support magnétique et la fixation, Détartrer la pompe, Remplacer le kit de pièces d'usure |

</details>

<details>
<summary>Tunze (3)</summary>

|  | Modèle | Puissance | Tâches |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Silence / Silence PRO |  | Nettoyer la crépine d'aspiration, Nettoyage de la pompe, Détartrer la pompe, Remplacer le kit de pièces d'usure |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle nanostream |  | Nettoyage de la pompe, Nettoyer le support magnétique et la fixation, Détartrer la pompe, Remplacer le kit de pièces d'usure |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle stream / stream 3 |  | Nettoyage de la pompe, Nettoyer le support magnétique et la fixation, Détartrer la pompe, Remplacer le kit de pièces d'usure |

</details>

</details>

<details>
<summary><b>Pompe de remontée</b> (1)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modèle | Puissance | Tâches |
|---|---|---|---|
|  | DCP / MDP |  | Nettoyer la crépine d'aspiration, Nettoyage de la pompe, Détartrer la pompe, Remplacer le kit de pièces d'usure |

</details>

</details>

</details>

<details>
<summary><b>Tâches d'entretien</b> (106)</summary>

| Id | Tâche | Périodicité | Icône |
|---|---|---|---|
| `ac_condensate_check` | Vérifier l'écoulement des condensats | 6 mois (3-12) | mdi:water-outline |
| `ac_exchanger_clean` | Nettoyer et désinfecter les échangeurs intérieurs | annuel, 01/05 (-30 j) | mdi:spray |
| `ac_filters_clean` | Nettoyer les filtres des unités intérieures | 1 mois (1-4) | mdi:air-filter |
| `ac_outdoor_clean` | Nettoyer l'unité extérieure | 6 mois (3-12) | mdi:hvac |
| `ac_remote_batteries` | Remplacer les piles des télécommandes | 2 ans (1-4) | mdi:battery |
| `ato_sensor_clean` | Nettoyage du capteur de niveau | 1 mois (1-3) | mdi:water-plus |
| `boiler_service` | Entretien de la chaudière | 1 an | mdi:water-boiler |
| `carbon_replace` | Remplacer le charbon actif | 4 semaines (2-9) | mdi:grain |
| `chiller_condenser_clean` | Nettoyage du condenseur | 6 mois (3-12) | mdi:snowflake |
| `chimney_sweep` | Ramonage | 1 an | mdi:fireplace |
| `co_detector_test` | Tester le détecteur de CO | 1 mois (1-4) | mdi:molecule-co |
| `dishwasher_filter` | Lave-vaisselle : nettoyer le filtre | 1 mois (1-4) | mdi:dishwasher |
| `dryer_condenser` | Sèche-linge : nettoyer le condenseur | 1 mois (1-4) | mdi:tumble-dryer |
| `dusting` | Dépoussiérage et sel | 3 mois (2-4) | mdi:broom |
| `expansion_vessel_check` | Contrôler le vase d'expansion | 1 an (1-2) | mdi:gauge-low |
| `fan_clean` | Nettoyage du ventilateur | 3 mois (1-6) | mdi:fan |
| `fridge_defrost` | Réfrigérateur : dégivrer et nettoyer la grille arrière | 1 an (1-2) | mdi:fridge-outline |
| `fridge_water_filter` | Réfrigérateur : remplacer le filtre à eau | 6 mois (3-12) | mdi:fridge |
| `glass_clean` | Nettoyer les vitres | 7 jours (3-21) | mdi:square-opacity |
| `gutters_clean` | Nettoyer les gouttières | annuel, 15/11 (-30 j) | mdi:home-roof |
| `heat_pump_evaporator_clean` | Nettoyage de l'évaporateur | 12 mois (6-12) | mdi:heat-pump |
| `heater_clean` | Nettoyage du chauffage | 3 mois (1-6) | mdi:spray-bottle |
| `heater_test` | Test du chauffage | 1 mois (1-3) | mdi:thermometer-check |
| `heating_power_flush` | Désembouage du circuit | 5 ans (2-10) | mdi:water-sync |
| `heating_pressure_check` | Vérifier la pression du circuit | 1 mois (1-4) | mdi:gauge |
| `heating_sludge_filter_clean` | Nettoyer le pot à boues (filtre magnétique) | annuel, 01/09 (-30 j) | mdi:magnet |
| `hood_carbon_filter` | Hotte : remplacer le filtre charbon | 6 mois (3-12) | mdi:grain |
| `hood_grease_filter` | Hotte : nettoyer le filtre à graisse | 1 mois (1-4) | mdi:stove |
| `hp_circuit_filter_clean` | PAC : nettoyer le filtre du circuit | 1 an (1-2) | mdi:filter |
| `hp_outdoor_clean` | PAC : nettoyer l'unité extérieure | 6 mois (3-12) | mdi:heat-pump-outline |
| `hvac_leak_check` | Contrôle d'étanchéité du fluide frigorigène | 1 an (1-2) | mdi:gauge |
| `hvac_pro_service` | Entretien par un professionnel (PAC / clim 4 à 70 kW) | 2 ans (1-4) | mdi:account-hard-hat |
| `icp_test` | Analyse ICP / test eau labo | 3 mois (1-6) | mdi:flask-outline |
| `irrigation_controller_batteries` | Arrosage : remplacer les piles du programmateur | annuel, 01/04 (-30 j) | mdi:battery |
| `irrigation_prefilter` | Arrosage : nettoyer le pré-filtre | 1 mois (1-4) | mdi:sprinkler |
| `irrigation_restart` | Arrosage : remise en service | annuel, 01/04 (-30 j) | mdi:sprinkler-variant |
| `irrigation_winterize` | Arrosage : purger avant le gel | annuel, 01/11 (-30 j) | mdi:snowflake |
| `magnet_holder_clean` | Nettoyer le support magnétique et la fixation | 6 semaines (4-17) | mdi:magnet |
| `mower_blades` | Tondeuse robot : changer les lames | 2 mois (1-4) | mdi:robot-mower |
| `mower_winterize` | Tondeuse robot : hivernage | annuel, 15/11 (-30 j) | mdi:robot-mower-outline |
| `needle_wheel_clean` | Nettoyer le rotor à aiguilles | 2 mois (1-4) | mdi:fan |
| `pellet_stove_clean` | Poêle à granulés : vider le cendrier, nettoyer le creuset | 1 semaine (1-4) | mdi:fireplace |
| `pool_cartridge_clean` | Nettoyer la cartouche du filtre | 2 semaines (1-4) | mdi:filter |
| `pool_cover_clean` | Nettoyer le volet ou la bâche | annuel, 01/04 (-30 j) | mdi:window-shutter |
| `pool_dosing_strainer_replace` | Remplacer la crépine de la pompe doseuse | 1 an (1-2) | mdi:filter-outline |
| `pool_dosing_tube_replace` | Remplacer le tube péristaltique | 1 an (1-2) | mdi:pipe |
| `pool_ec_calibrate` | Étalonner la sonde EC (conductivité) | 3 mois (1-6) | mdi:tune-variant |
| `pool_ec_clean` | Nettoyer la sonde EC (conductivité) | 1 mois (1-4) | mdi:test-tube-empty |
| `pool_filter_backwash` | Contre-lavage du filtre | 2 semaines (1-4) | mdi:filter |
| `pool_glass_replace` | Remplacer le verre filtrant | 10 ans (5-20) | mdi:grain |
| `pool_hp_condensate_check` | Vérifier l'écoulement des condensats | annuel, 01/04 (-30 j) | mdi:water-outline |
| `pool_hp_cover` | Mettre la housse d'hivernage | annuel, 15/10 (-30 j) | mdi:umbrella-outline |
| `pool_hp_drain` | Vidanger l'échangeur avant l'hiver | annuel, 15/10 (-30 j) | mdi:water-off |
| `pool_hp_fittings_check` | Vérifier les raccords, les fuites et le contacteur de débit | annuel, 01/04 (-30 j) | mdi:pipe-leak |
| `pool_hp_flow_check` | Contrôler le débit et le réglage du by-pass | annuel, 01/04 (-30 j) | mdi:valve |
| `pool_hp_pro_check` | Contrôle par un professionnel (fluide, électrique) | 2 ans (1-4) | mdi:account-hard-hat |
| `pool_orp_calibrate` | Étalonner la sonde Redox (ORP) | 3 mois (1-6) | mdi:tune-variant |
| `pool_orp_clean` | Nettoyer la sonde Redox (ORP) | 1 mois (1-4) | mdi:test-tube-empty |
| `pool_ph_calibrate` | Étalonner la sonde pH | 3 mois (1-6) | mdi:tune-variant |
| `pool_ph_clean` | Nettoyer la sonde pH | 1 mois (1-4) | mdi:test-tube-empty |
| `pool_prefilter_clean` | Panier de préfiltre | 1 semaine (1-4) | mdi:filter |
| `pool_prefilter_seal_check` | Vérifier le joint et le couvercle du pré-filtre | 6 mois (3-12) | mdi:circle-outline |
| `pool_restart` | Remise en route de la piscine | annuel, 15/04 (-30 j) | mdi:pool |
| `pool_robot_brushes_check` | Robot : vérifier les brosses et les chenilles | 6 mois (3-12) | mdi:brush |
| `pool_robot_filter_clean` | Robot : nettoyer le filtre | 1 semaine (1-4) | mdi:robot-vacuum |
| `pool_salt_cell_descale` | Détartrer la cellule de l'électrolyseur | 3 mois (1-6) | mdi:spray-bottle |
| `pool_salt_cell_replace` | Remplacer la cellule de l'électrolyseur | 5 ans (2-10) | mdi:battery-sync |
| `pool_sand_replace` | Remplacer le sable du filtre | 5 ans (2-10) | mdi:grain |
| `pool_skimmer_baskets` | Vider les paniers de skimmer | 1 semaine (1-4) | mdi:basket-outline |
| `pool_water_analysis` | Analyse complète de l'eau (TAC, TH, stabilisant) | 1 mois (1-4) | mdi:test-tube |
| `pool_waterline_clean` | Nettoyer la ligne d'eau | 2 semaines (1-4) | mdi:waves |
| `pool_winterize` | Hivernage de la piscine | annuel, 15/10 (-30 j) | mdi:snowflake |
| `probe_calibrate` | Étalonner la sonde | 3 mois (1-6) | mdi:tune-variant |
| `probe_clean` | Nettoyer la sonde | 2 mois (1-4) | mdi:test-tube |
| `pump_clean` | Nettoyage de la pompe | 3 mois (1-6) | mdi:pump |
| `pump_descale` | Détartrer la pompe | 6 mois (3-12) | mdi:spray-bottle |
| `radiators_bleed` | Purger les radiateurs | annuel, 01/10 (-30 j) | mdi:radiator |
| `rcd_test` | Tester le disjoncteur différentiel | 6 mois (3-12) | mdi:flash-alert |
| `reactor_media_replace` | Remplacement du média | 3 mois (1-6) | mdi:flask |
| `resin_replace` | Remplacer les résines | 2 mois (1-4) | mdi:dots-hexagon |
| `rodi_filter_replace` | Remplacer les filtres RO/DI | 6 mois (3-12) | mdi:water-opacity |
| `sand_vacuum` | Siphonner le sable | 4 semaines (2-8) | mdi:vacuum |
| `skimmer_body_descale` | Détartrer le corps de l'écumeur | 6 mois (3-12) | mdi:spray-bottle |
| `skimmer_clean` | Nettoyage de l'écumeur | 1 semaine (1-4) | mdi:flask-empty-outline |
| `skimmer_cup_clean` | Nettoyer le gobelet | 2 semaines (1-4) | mdi:cup-water |
| `smoke_detector_battery` | Remplacer les piles des détecteurs de fumée | 1 an (1-2) | mdi:battery-alert |
| `smoke_detector_replace` | Remplacer le détecteur de fumée | 10 ans (5-20) | mdi:smoke-detector-variant |
| `smoke_detector_test` | Tester les détecteurs de fumée | 1 mois (1-4) | mdi:smoke-detector |
| `sock_replace` | Changer la chaussette | 7 jours (3-21) | mdi:sack |
| `softener_salt_refill` | Sel de l'adoucisseur | 4 semaines (1-8) | mdi:shaker-outline |
| `softener_service` | Entretien de l'adoucisseur | 1 an (1-2) | mdi:wrench |
| `strainer_clean` | Nettoyer la crépine d'aspiration | 6 semaines (3-9) | mdi:filter-variant |
| `sump_clean` | Nettoyer le bac décanteur | 3 mois (1-6) | mdi:waves-arrow-right |
| `thermostat_batteries` | Remplacer les piles des thermostats et des têtes connectées | annuel, 01/09 (-30 j) | mdi:battery-sync |
| `uv_lamp_replace` | Remplacement de la lampe UV | 12 mois (6-12) | mdi:lightbulb-on |
| `uv_quartz_clean` | Nettoyage de la gaine quartz | 6 mois (3-12) | mdi:spray-bottle |
| `venturi_clean` | Nettoyer le venturi et le tuyau d'air | 4 semaines (2-8) | mdi:weather-windy |
| `visual_inspection` | Inspection visuelle | 1 mois (1-3) | mdi:eye |
| `vmc_filter_replace` | Filtres de VMC | 6 mois (3-12) | mdi:air-filter |
| `vmc_vent_clean` | Nettoyage des bouches | 12 mois (6-12) | mdi:hvac |
| `washer_maintenance` | Lave-linge : nettoyer le filtre de vidange, cycle d'entretien | 3 mois (1-6) | mdi:washing-machine |
| `water_change` | Changement d'eau | 2 semaines (1-52) | mdi:water-sync |
| `water_filter_cartridge` | Remplacer la cartouche du filtre d'arrivée d'eau | 6 mois (3-12) | mdi:water-opacity |
| `water_heater_descale` | Ballon d'eau chaude : détartrage et anode | 2 ans (1-4) | mdi:water-boiler-alert |
| `water_heater_safety_valve` | Ballon d'eau chaude : manœuvrer le groupe de sécurité | 1 mois (1-4) | mdi:water-boiler |
| `wear_parts_replace` | Remplacer le kit de pièces d'usure | 24 mois (12-36) | mdi:cog-refresh |

</details>

<details>
<summary><b>Suppléments</b> (120, 13 marques, par type et par marque)</summary>

<details>
<summary><b>KH</b> (16)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Component 2+ |  |
|  | KH Buffer |  |
| <img src="../../supplements/items/aqua-forest-kh-plus/thumb.webp" width="48" alt=""> | KH Plus | +0.05 dkh KH |

</details>

<details>
<summary>ATI (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-1/thumb.webp" width="48" alt=""> | Essential Pro 1 |  |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Reef Code B | +0.084 dkh KH |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Liquid alkalinity |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | B-Ionic Component 1 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Balling light KH |  |

</details>

<details>
<summary>LCA (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-kh-booster/thumb.webp" width="48" alt=""> | KH Booster |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-b/thumb.webp" width="48" alt=""> | Aragonite B |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-kh-alkalinity-foundation-b/thumb.webp" width="48" alt=""> | KH/Alkalinity (Foundation B) | +0.1 dkh KH |
|  | KH/Alkalinity (Powder) |  |

</details>

<details>
<summary>Seachem (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Reef Carbonate |  |
|  | Reef Fusion 2 | +0.123 dkh KH |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Balling B |  |
|  | Liquid Buffer |  |

</details>

</details>

<details>
<summary><b>Ca</b> (17)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/aqua-forest-ca-plus/thumb.webp" width="48" alt=""> | Ca Plus | +2.0 ppm Ca |
|  | Calcium |  |
|  | Component 1+ |  |

</details>

<details>
<summary>ATI (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-2/thumb.webp" width="48" alt=""> | Essential Pro 2 |  |

</details>

<details>
<summary>Brightwell (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Calcion | +1.514 ppm Ca |
|  | Liquid Reef |  |
|  | Reef Code A | +0.606 ppm Ca |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Liquid Calcium |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | B-Ionic Component 2 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Balling light Ca |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-a/thumb.webp" width="48" alt=""> | Aragonite A |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-calcium-foundation-a/thumb.webp" width="48" alt=""> | Calcium (Foundation A) | +2.0 ppm Ca |
|  | Calcium (Powder) |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Reef Calcium | +0.48 ppm Ca |
|  | Reef Complete | +1.6 ppm Ca |
|  | Reef Fusion 1 | +1.0 ppm Ca |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Balling A |  |

</details>

</details>

<details>
<summary><b>Mg</b> (12)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Component 3+ |  |
|  | Magnesium |  |
| <img src="../../supplements/items/aqua-forest-mg-plus/thumb.webp" width="48" alt=""> | Mg Plus | +1.0 ppm Mg |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Hydrate - MG | +0.738 ppm Mg |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Magnesium Mix |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | B-Ionic Magnesium |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Balling light Mg |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-c/thumb.webp" width="48" alt=""> | Aragonite C |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-magnesium-foundation-c/thumb.webp" width="48" alt=""> | Magnesium (Foundation C) | +1.0 ppm Mg |
|  | Magnesium (Powder) |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Balling C |  |
| <img src="../../supplements/items/tropic-marin-bio-magnesium/thumb.webp" width="48" alt=""> | Bio-Magnesium |  |

</details>

</details>

<details>
<summary><b>oligo-éléments</b> (32)</summary>

<details>
<summary>Brightwell (5)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Ferrion | +0.038 ppm Fe |
|  | Koralcolor |  |
|  | Potassion | +0.795 ppm K |
|  | Replenish |  |
|  | Strontion |  |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Part C |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Transition elements |  |

</details>

<details>
<summary>Fauna Marine (6)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Balling light  trace 1 |  |
|  | Balling light  trace 2 |  |
|  | Balling light  trace 3 |  |
|  | Blue trace elements |  |
|  | Green trace elements |  |
|  | Red trace elements |  |

</details>

<details>
<summary>LCA (5)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-iron-dtpa/thumb.webp" width="48" alt=""> | Iron DTPA |  |
| <img src="../../supplements/items/lca-micro-mix-premium/thumb.webp" width="48" alt=""> | Micro Mix Premium |  |
| <img src="../../supplements/items/lca-micro-mix-shrimp-safe/thumb.webp" width="48" alt=""> | Micro Mix Shrimp Safe |  |
| <img src="../../supplements/items/lca-np-free/thumb.webp" width="48" alt=""> | NP Free |  |
| <img src="../../supplements/items/lca-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.25 ppm K |

</details>

<details>
<summary>Quantum (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-kalium/thumb.webp" width="48" alt=""> | Bio Kalium |  |
| <img src="../../supplements/items/quantum-bio-metals/thumb.webp" width="48" alt=""> | Bio Metals |  |
| <img src="../../supplements/items/quantum-gbio-gen/thumb.webp" width="48" alt=""> | Gbio Gen |  |

</details>

<details>
<summary>Red Sea (5)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-bio-active-colors-d/thumb.webp" width="48" alt=""> | Bio Active (Colors D) |  |
| <img src="../../supplements/items/red-sea-iodine-colors-a/thumb.webp" width="48" alt=""> | Iodine (Colors A) | +0.03 ppm I |
| <img src="../../supplements/items/red-sea-iron-colors-c/thumb.webp" width="48" alt=""> | Iron (Colors C) | +0.02 ppm Fe |
| <img src="../../supplements/items/red-sea-potassium-colors-b/thumb.webp" width="48" alt=""> | Potassium (Colors B) | +1.75 ppm K |
| <img src="../../supplements/items/red-sea-reef-energy-plus/thumb.webp" width="48" alt=""> | Reef Energy Plus |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Reef Iodine |  |
|  | Reef Strontium |  |
|  | Reef Trace |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | A Element |  |
|  | K Element |  |
| <img src="../../supplements/items/tropic-marin-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.009 ppm K |

</details>

</details>

<details>
<summary><b>nutriments</b> (13)</summary>

<details>
<summary>ESV (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Transition elements plus |  |

</details>

<details>
<summary>LCA (8)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-all-in-one-premium/thumb.webp" width="48" alt=""> | All-in-One Premium |  |
| <img src="../../supplements/items/lca-all-in-one-premium-plus/thumb.webp" width="48" alt=""> | All-in-One Premium+ |  |
| <img src="../../supplements/items/lca-all-in-one-shrimp-safe/thumb.webp" width="48" alt=""> | All-in-One Shrimp Safe |  |
| <img src="../../supplements/items/lca-low-tech-complete/thumb.webp" width="48" alt=""> | Low Tech Complete |  |
| <img src="../../supplements/items/lca-macro-mix-npk/thumb.webp" width="48" alt=""> | Macro Mix NPK |  |
| <img src="../../supplements/items/lca-nitrogen/thumb.webp" width="48" alt=""> | Nitrogen |  |
| <img src="../../supplements/items/lca-phosphorus/thumb.webp" width="48" alt=""> | Phosphorus |  |
| <img src="../../supplements/items/lca-pps-pro/thumb.webp" width="48" alt=""> | PPS Pro |  |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-no3po4-x/thumb.webp" width="48" alt=""> | NO3PO4-X |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Elimi-NP |  |
| <img src="../../supplements/items/tropic-marin-np-bacto-balance/thumb.webp" width="48" alt=""> | NP-Bacto-Balance |  |
|  | Plus-NP |  |

</details>

</details>

<details>
<summary><b>nourriture</b> (7)</summary>

<details>
<summary>Brightwell (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | KoralAmino |  |
|  | Restore |  |

</details>

<details>
<summary>Fauna Marine (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Amin |  |
|  | Min S |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-enhance/thumb.webp" width="48" alt=""> | Bio enhance |  |

</details>

<details>
<summary>Seachem (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Reef Plus |  |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-amino-organic/thumb.webp" width="48" alt=""> | Amino Organic |  |

</details>

</details>

<details>
<summary><b>lot</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-program/thumb.webp" width="48" alt=""> | ReefCare |  |

</details>

</details>

<details>
<summary><b>saumure</b> (1)</summary>

<details>
<summary>DIY (1)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/diy-brine/thumb.webp" width="48" alt=""> | Brine | salinité (200 g/L) |

</details>

</details>

<details>
<summary><b>autre</b> (21)</summary>

<details>
<summary>LCA (11)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-advanced-red/thumb.webp" width="48" alt=""> | Advanced Red |  |
| <img src="../../supplements/items/lca-biostim/thumb.webp" width="48" alt=""> | Biostim |  |
| <img src="../../supplements/items/lca-carbon-plus/thumb.webp" width="48" alt=""> | Carbon Plus |  |
| <img src="../../supplements/items/lca-gh-booster-planted/thumb.webp" width="48" alt=""> | GH Booster Planted |  |
| <img src="../../supplements/items/lca-pest-protect/thumb.webp" width="48" alt=""> | Pest Protect |  |
| <img src="../../supplements/items/lca-purify/thumb.webp" width="48" alt=""> | Purify |  |
| <img src="../../supplements/items/lca-purify-protect/thumb.webp" width="48" alt=""> | Purify + Protect |  |
| <img src="../../supplements/items/lca-purify-plus/thumb.webp" width="48" alt=""> | Purify Plus |  |
| <img src="../../supplements/items/lca-shrimp-mineral-premium/thumb.webp" width="48" alt=""> | Shrimp Mineral Premium |  |
| <img src="../../supplements/items/lca-shrimp-vitality/thumb.webp" width="48" alt=""> | Shrimp Vitality |  |
| <img src="../../supplements/items/lca-tannin-plus/thumb.webp" width="48" alt=""> | Tannin Plus |  |

</details>

<details>
<summary>Red Sea (4)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-part-1-calcium-magnesium/thumb.webp" width="48" alt=""> | Part 1: Calcium & Magnesium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-2-kh-alkalinity-ph-stabilizer/thumb.webp" width="48" alt=""> | Part 2: KH/Alkalinity &PH stabilizer |  |
| <img src="../../supplements/items/red-sea-reefcare-part-3-iodine-potassium/thumb.webp" width="48" alt=""> | Part 3: Iodine & Potassium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-4-iron-bioactive-elements/thumb.webp" width="48" alt=""> | Part 4: Iron & Bioactive elements |  |

</details>

<details>
<summary>Triton (4)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
|  | Core7 elements 1 |  |
|  | Core7 elements 2 |  |
|  | Core7 elements 3A |  |
|  | Core7 elements 3B |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Supplément | 1 mL dans 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-all-for-reef/thumb.webp" width="48" alt=""> | All-For-Reef |  |
| <img src="../../supplements/items/tropic-marin-carbo-calcium/thumb.webp" width="48" alt=""> | Carbo Calcium |  |

</details>

</details>

</details>

<details>
<summary><b>Paramètres de l'eau</b> (20, par catégorie)</summary>

<details>
<summary><b>physique</b> (5)</summary>

| Symbole | Paramètre | Unité | Plage récifale |
|---|---|---|---|
| O2 | Oxygène dissous | mg/L | 6-9 (7) |
| pH | pH | pH | 7.8-8.4 (8.2) |
| ORP | Potentiel redox | mV | 300-450 (380) |
| Sal | Salinité | ppt | 33-35 (35) |
| T | Température | °C | 24-27 (25.5) |

</details>

<details>
<summary><b>lumière</b> (3)</summary>

| Symbole | Paramètre | Unité | Plage récifale |
|---|---|---|---|
| PAR | PAR | µmol/s·m² |  |
| CCT | Température de couleur | K |  |
| Lux | Éclairement | lx |  |

</details>

<details>
<summary><b>alcalinité</b> (1)</summary>

| Symbole | Paramètre | Unité | Plage récifale |
|---|---|---|---|
| KH | Alcalinité | dKH | 7-8.5 (8) |

</details>

<details>
<summary><b>élément majeur</b> (2)</summary>

| Symbole | Paramètre | Unité | Plage récifale |
|---|---|---|---|
| Ca | Calcium | ppm | 410-450 (430) |
| Mg | Magnésium | ppm | 1250-1400 (1340) |

</details>

<details>
<summary><b>élément mineur</b> (2)</summary>

| Symbole | Paramètre | Unité | Plage récifale |
|---|---|---|---|
| K | Potassium | ppm | 380-420 (400) |
| Sr | Strontium | ppm | 8-10 (9) |

</details>

<details>
<summary><b>oligo-élément</b> (2)</summary>

| Symbole | Paramètre | Unité | Plage récifale |
|---|---|---|---|
| Fe | Fer | ppb | 5-20 (5) |
| I | Iode | ppb | 40-80 (60) |

</details>

<details>
<summary><b>nutriment</b> (5)</summary>

| Symbole | Paramètre | Unité | Plage récifale |
|---|---|---|---|
| NH3 | Ammoniac (libre) | ppm | 0-0.02 (0) |
| NH4 | Ammonium | ppm | 0-0.1 (0) |
| NO3 | Nitrate | ppm | 1-10 (5) |
| NO2 | Nitrite | ppm | 0-0.05 (0) |
| PO4 | Phosphate | ppm | 0.02-0.1 (0.05) |

</details>

</details>

<details>
<summary><b>Tests d'eau</b> (12, 3 marques, par paramètre et par marque)</summary>

<details>
<summary><b>KH</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Marine KH Test | KH (titrage) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Reef Foundation Pro Alkalinity Test | KH (titrage) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | KH/Alkalinity Profi Test | KH (titrage) |

</details>

</details>

<details>
<summary><b>Ca</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Marine Calcium Test | Ca (titrage) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Reef Foundation Pro Calcium Test | Ca (titrage) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Calcium Profi Test | Ca (titrage) |

</details>

</details>

<details>
<summary><b>Mg</b> (2)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Reef Foundation Pro Magnesium Test | Mg (titrage) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Mg Profi Test | Mg (titrage) |

</details>

</details>

<details>
<summary><b>K</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Kalium Potassium Test (colour 2) | K (titrage) |

</details>

</details>

<details>
<summary><b>NO3</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Nitrate Test Kit | NO3 (lecture directe) |

</details>

</details>

<details>
<summary><b>I</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Marine Iodine Test | I (lecture directe) |

</details>

</details>

<details>
<summary><b>no2</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Paramètres |
|---|---|---|
|  | Nitrite Test Kit | no2 (lecture directe) |

</details>

</details>

</details>

<!-- catalog:end -->

## Licence

Données et visuels du catalogue : CC BY 4.0. Scripts : MIT. Voir [LICENSE.md](../../LICENSE.md).
