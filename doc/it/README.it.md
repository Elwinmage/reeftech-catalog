# reeftech-catalog
> <a href="https://elwinmage.github.io/elwintech/it/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Fa parte di [**ElwinTech**](https://elwinmage.github.io/elwintech/it/) — tutta la casa in Home Assistant, con la sua vista 3D animata: edificio, acqua, acquario, manutenzione e infrastruttura.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reeftech-catalog.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/reeftech-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/reeftech-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/blob/main/LICENSE.md)

**Lingue disponibili:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

Catalogo di dati dell'ecosistema ReefTech: attrezzature non connesse con le loro
attività di manutenzione, integratori da dosare, parametri di riferimento e test dell'acqua. Aggiungere un modello di riscaldatore o un nuovo
integratore è una pull request qui, non una nuova versione delle integrazioni o
delle schede.

| Sezione | Contenuto | Scaricata da | Mostrata da |
|---|---|---|---|
| `equipment` | libreria delle attività, categorie di attrezzature (immagine generica e attività), modelli di attrezzature | [reef_maintenance](https://github.com/Elwinmage/ha-reef-maintenance-component) (ambito `aquarium`), [maintenance_hub](https://github.com/Elwinmage/ha-maintenance-hub) (tutti gli ambiti) | ha-reef-card (prese RSPower, vista di manutenzione), scheda del maintenance hub |
| `supplements` | integratori, immagini dei flaconi, dati di dosaggio | [redsea](https://github.com/Elwinmage/ha-reefbeat-component) | ha-reef-card (ReefDose) |
| `parameters` | parametri dell'acqua: unità, intervallo di riferimento e, per quelli che ReefDose può regolare, i dati `regulation` (tolleranza, massima correzione giornaliera, passo) | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component) | ha-reef-card (parametri della vasca, ReefDose) |
| `water_tests` | kit di test dell'acqua e misuratori elettronici, con le tabelle di conversione delle loro titolazioni e i colori delle loro scale colorimetriche | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component), [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter-firmware) | ha-reef-card (ReefDose) |

Le schede non accedono mai alla rete: le integrazioni scaricano le versioni, le
verificano, le conservano sotto `<config>` e le servono in locale, con
un'istantanea integrata per il primo avvio e per le installazioni offline. Il lato integrazione
è scritto una sola volta in [`client/`](../../client) e copiato in ogni integrazione da
`scripts/sync_client.py`. Vedere [doc/consumers.md](../../doc/consumers.md).

## Struttura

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

Il nome di un file o di una cartella è l'id della voce. Gli id sono **stabili**: le
configurazioni degli utenti vi fanno riferimento, quindi una voce non viene mai rinominata, solo rimossa.

## Parametri

Un parametro ha una `unit` di visualizzazione, un intervallo di riferimento `range` (`min`, `low`, `optimal`,
`high`, `max`) e, quando ReefDose può regolarlo, un blocco `regulation` in quella
unità: `tolerance` (scarto dall'obiettivo sotto il quale non si corregge nulla),
`max_rate` (massima correzione al giorno) e `step`. L'obiettivo predefinito è
`range.optimal`; un parametro senza `regulation` non viene proposto per la
regolazione. Gli oligoelementi sono in ppb (iodio, ferro).

## Test dell'acqua

Una voce è un prodotto (un kit, un misuratore elettronico) che misura un `parameter`
del catalogo dei parametri, nell'unità di quel parametro (un solo test, tenuto nella
lista `tests` per via del formato). Un kit che analizza più parametri è una
voce per parametro; due intervalli dello stesso parametro sono due voci.

- `method: direct`: il valore si legge (misuratore, scala colorimetrica). Un `range`
  facoltativo dice che cosa il test è in grado di leggere.
- `reaction_time_s` (facoltativo): secondi di attesa tra l'ultimo reagente e
  la lettura, secondo le istruzioni del kit. I lettori di colore lo usano per
  i loro timer di reazione.
- `method: titration`: l'utente conta il reagente usato (`ml` o `drops`) e
  la `table` del produttore (punti `amount -> value`) lo trasforma in un valore;
  tra due punti il valore è interpolato linearmente, fuori dalla tabella
  non si estrapola nulla. L'intervallo leggibile deriva dalla tabella.
- Le tabelle provengono dai manuali dei produttori; `verified: true` richiede una `source`.
  Un test non verificato si può usare: la scheda mostra un avviso che la sua tabella non
  è stata controllata.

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

`client/catalog_conversion.py` esegue la conversione per i consumatori.

## Attrezzature

- Gli **ambiti** (`aquarium`, `pool`, `home`) dicono dove vive un'attrezzatura.
  reef_maintenance tiene le voci `aquarium`, maintenance_hub le tiene tutte.
- Una **categoria** funziona da sola: un'attrezzatura collegata a «Stufa» riceve già
  un'immagine e le consuete attività della categoria. Un **modello** si limita ad affinarla (immagine propria,
  potenza nominale, altri intervalli).
- Le **attività** sono modelli condivisi (`equipment/tasks/`) che portano nomi e
  descrizioni in tutte le lingue. Categorie e modelli vi fanno riferimento e possono
  ridefinire `schedule` e `regulatory`. Un modello mantiene le attività della propria categoria, a meno che
  `inherit_maintenance` sia `false`.
- Le **periodicità** sono `interval` (unità `days`/`weeks`/`months`/`years`,
  con un valore predefinito e i limiti entro cui l'utente può scegliere) oppure `seasonal`
  (data di riferimento annuale, attività dovuta `window_days` prima di essa).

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

## Integratori

I 95 integratori di ha-reef-card (12 marche, con le immagini dei loro flaconi) vivono
qui; la scheda non li incorpora più.

- `uid`: uid del cloud Red Sea (la scheda e redsea cercano gli integratori tramite esso);
  `fullname`: `<marca> - <nome>` come lo conosce la libreria ReefBeat. Entrambi sono
  univoci e non cambiano mai.
- `name` è il nome del prodotto come stampato (non tradotto); `display_name` e
  `short_name` sono le etichette della testa dosatrice e dell'immagine del flacone.
- `sizes`: formati del flacone in mL proposti per il volume del contenitore.
- `kind`: `kh`, `ca`, `mg`, `trace`, `nutrient`, `food`, `bundle`, `brine`,
  `other`.
- `bundle` (solo tipo `bundle`): le sue parti, ciascuna un altro integratore del
  catalogo, con uno slot e un rapporto di dosaggio rispetto alla parte 1 (Red Sea ReefCare).
- `effects`: aumento di un parametro per **1 mL in 100 L**, usato dalla proposta
  automatica della dose. I valori fuori da limiti plausibili vengono rifiutati dai controlli.
- `verified`: dati di dosaggio verificati presso il produttore, con una `source`.
  Gli effetti non verificati non vengono mai usati per le proposte automatiche.
- `brine` (salamoia fai da te) è l'unico tipo con `concentration_g_l` e l'unico
  autorizzato a pilotare la regolazione della salinità (`"regulation": ["salinity"]`); il suo
  aumento si calcola dalla concentrazione, quindi non ha `effects`.

## Versioni

*Actions → Release* pubblica una sezione o entrambe (`all`, il valore predefinito), con
una versione del tipo `2026.11.0`. Ogni sezione mantiene le proprie versioni; con `all`, una
sezione senza modifiche dalla sua versione precedente viene saltata.
`min_integration` prende un'unica lista per entrambe le sezioni (`redsea=2.1.0
reef_maintenance=0.3.0`), e ogni sezione mantiene i propri consumatori.

- `<section>-<version>`: gli archivi delle voci modificate, il manifest
  e le note. Le voci invariate continuano a puntare alla versione che le ha costruite,
  così le integrazioni scaricano solo ciò che è cambiato. **Non eliminate mai una versione
  numerata.**
- `<section>-latest`: solo il `manifest.json` corrente, a un URL fisso.

Ogni versione porta anche `schema.zip`: gli schemi JSON della sezione (solo
dati, mai codice), a cui rimanda il record `schema` del manifest. Gli strumenti che
modificano il catalogo verificano le proprie bozze sugli schemi della versione che le
integrazioni hanno installato; le integrazioni che leggono le voci lo ignorano.

Dopo una versione, eseguite `sync_client.py` affinché la versione successiva di ogni
integrazione distribuisca un'istantanea integrata aggiornata.

Il manifest indica, per ogni voce, il tipo, gli ambiti, l'archivio, lo sha256, la dimensione e la
versione che l'ha modificata per ultima, oltre alla versione più vecchia di ogni integrazione in grado
di leggere la sezione (`min_integration`).

## Controlli

```
pip install -r requirements.txt
pre-commit install                  # same checks as the CI, before each commit
python scripts/validate.py          # errors fail, warnings are listed
python scripts/validate.py --strict # warnings fail too
python scripts/readme_catalog.py    # refresh the lists of the READMEs (the CI does it after a merge)
pytest --cov=scripts --cov=client
python scripts/sync_client.py --base .. [--check]  # refresh the integrations' copies
```

Gli avvisi riguardano le traduzioni mancanti di attività e attrezzature (`en` è
obbligatorio, `fr de es it pl pt` attesi), le immagini mancanti e i dati di dosaggio
non verificati. Vedere
[CONTRIBUTING.md](../../CONTRIBUTING.md) per aggiungere una voce.

## Contenuto del catalogo

Gli elenchi qui sotto sono scritti da `scripts/readme_catalog.py` a partire dal catalogo
stesso. Il workflow *README lists* li aggiorna dopo ogni merge su `main`,
quindi una pull request aggiunge soltanto la cartella della propria voce.

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Categorie di attrezzature</b> (43)</summary>

|  | Id | Categoria | Ambiti | Attività predefinite |
|---|---|---|---|---|
|  | `air_conditioner` | Air conditioner | home | Clean indoor unit filters, Clean and disinfect indoor coils, Clean the outdoor unit, Check condensate drain, Replace remote control batteries, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
|  | `aquarium` | Aquarium (routine) | aquarium | Cambio d'acqua, Pulire i vetri, Analisi ICP / test acqua in laboratorio, Sostituire i filtri RO/DI, Pulire la sump, Sifonare il letto di sabbia |
|  | `ato_pump` | Top-off pump | aquarium | Level sensor cleaning, Pump cleaning |
|  | `boiler` | Boiler | home | Boiler servicing, Chimney sweeping, Check heating circuit pressure, Check expansion vessel |
|  | `chiller` | Chiller | aquarium | Condenser cleaning |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | `circulation_pump` | Circulation pump | aquarium | Pump cleaning, Pulire il supporto magnetico e il fissaggio, Decalcificare la pompa, Sostituire il kit di parti soggette a usura |
|  | `co_detector` | Carbon monoxide detector | home | Test CO detector |
|  | `dishwasher` | Dishwasher | home | Dishwasher: clean the filter |
|  | `dryer` | Tumble dryer | home | Dryer: clean the condenser |
|  | `electrical_panel` | Electrical panel | home | Test residual-current device |
|  | `fan` | Cooling fan | aquarium | Fan cleaning |
|  | `fireplace` | Fireplace or stove | home | Chimney sweeping |
|  | `fridge` | Fridge | home | Fridge: defrost and clean rear grille, Fridge: replace water filter |
|  | `heat_pump` | Heat pump | home | Evaporator cleaning, Heat pump: clean the outdoor unit, Heat pump: clean the water circuit filter, Check heating circuit pressure, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
| <img src="../../equipment/categories/heater/thumb.webp" width="48" alt=""> | `heater` | Stufa | aquarium | Visual inspection, Heater test, Heater cleaning |
|  | `heating_circuit` | Central heating circuit | home | Bleed radiators, Check heating circuit pressure, Clean sludge / magnetic filter, Check expansion vessel, Power flush the heating circuit, Replace thermostat and radiator valve batteries |
|  | `house_exterior` | House exterior | home | Clean gutters |
|  | `irrigation` | Irrigation | home | Irrigation: clean the pre-filter, Irrigation: purge before frost, Irrigation: restart, Irrigation: replace controller batteries |
| <img src="../../equipment/categories/light/thumb.webp" width="48" alt=""> | `light` | Light | aquarium |  |
|  | `other` | Other equipment | aquarium, pool, home | Visual inspection |
|  | `pellet_stove` | Pellet or wood stove | home | Pellet stove: empty ash pan, clean burn pot, Chimney sweeping, Boiler servicing |
|  | `pool_basin` | Pool | pool | Pool winterizing, Pool restart, Empty skimmer baskets, Clean the waterline, Full water analysis (TA, TH, stabilizer) |
|  | `pool_cover` | Pool cover | pool | Clean pool cover |
|  | `pool_dosing` | Pool water treatment | pool | Clean pH probe, Calibrate pH probe, Clean ORP probe, Calibrate ORP probe, Clean EC probe, Calibrate EC probe, Replace dosing pump strainer, Replace peristaltic tube |
|  | `pool_filter` | Pool filter | pool | Filter backwash, Replace filter sand, Replace filter glass media |
|  | `pool_filter_cartridge` | Cartridge pool filter | pool | Clean filter cartridge, Check pre-filter lid and seal |
|  | `pool_heat_pump` | Pool heat pump | pool | Evaporator cleaning, Check condensate drain, Check flow rate and bypass setting, Check fittings, leaks and flow switch, Drain the heat exchanger before winter, Fit the winter cover, Professional check (refrigerant, electrical) |
|  | `pool_pump` | Pool pump | pool | Pre-filter basket, Check pre-filter lid and seal |
|  | `pool_robot` | Pool robot | pool | Robot: clean the filter, Robot: check brushes and tracks |
|  | `pool_salt_chlorinator` | Salt chlorinator | pool | Descale salt chlorinator cell, Replace salt chlorinator cell |
|  | `range_hood` | Range hood | home | Range hood: clean grease filter, Range hood: replace carbon filter |
|  | `reactor` | Media reactor | aquarium | Reactor media replacement, Pump cleaning |
|  | `return_pump` | Return pump | aquarium | Pulire il cestello di aspirazione, Pump cleaning, Decalcificare la pompa, Sostituire il kit di parti soggette a usura |
|  | `robot_mower` | Robot mower | home | Robot mower: replace blades, Robot mower: winterize |
| <img src="../../equipment/categories/skimmer/thumb.webp" width="48" alt=""> | `skimmer` | Protein skimmer | aquarium | Pulire il bicchiere di raccolta, Pulire il venturi e il tubo dell'aria, Pulire la girante ad aghi, Decalcificare il corpo dello schiumatoio, Sostituire il kit di parti soggette a usura |
|  | `smoke_detector` | Smoke detector | home | Test smoke detectors, Replace smoke detector batteries, Replace smoke detector |
| <img src="../../equipment/categories/uv_sterilizer/thumb.webp" width="48" alt=""> | `uv_sterilizer` | UV sterilizer | aquarium, pool | UV lamp replacement, Quartz sleeve cleaning |
|  | `ventilation` | Ventilation unit | home | Air vents cleaning |
|  | `ventilation_dual_flow` | Dual-flow ventilation unit | home | Air vents cleaning, Ventilation filters |
|  | `washing_machine` | Washing machine | home | Washing machine: clean drain filter, run a maintenance cycle |
|  | `water_filter` | Water inlet filter | home | Replace water inlet filter cartridge |
|  | `water_heater` | Water heater | home | Water heater: operate the safety group, Water heater: descale and check anode |
|  | `water_softener` | Water softener | home | Softener salt, Softener servicing |

</details>

<details>
<summary><b>Modelli di attrezzature</b> (7, per categoria e marca)</summary>

<details>
<summary><b>Circulation pump</b> (4)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modello | Potenza | Attività |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | SLW / MLW / SCP / SOW |  | Pump cleaning, Pulire il supporto magnetico e il fissaggio, Decalcificare la pompa, Sostituire il kit di parti soggette a usura |

</details>

<details>
<summary>Tunze (3)</summary>

|  | Modello | Potenza | Attività |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Silence / Silence PRO |  | Pulire il cestello di aspirazione, Pump cleaning, Decalcificare la pompa, Sostituire il kit di parti soggette a usura |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle nanostream |  | Pump cleaning, Pulire il supporto magnetico e il fissaggio, Decalcificare la pompa, Sostituire il kit di parti soggette a usura |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle stream / stream 3 |  | Pump cleaning, Pulire il supporto magnetico e il fissaggio, Decalcificare la pompa, Sostituire il kit di parti soggette a usura |

</details>

</details>

<details>
<summary><b>Return pump</b> (1)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modello | Potenza | Attività |
|---|---|---|---|
|  | DCP / MDP |  | Pulire il cestello di aspirazione, Pump cleaning, Decalcificare la pompa, Sostituire il kit di parti soggette a usura |

</details>

</details>

<details>
<summary><b>Stufa</b> (2)</summary>

<details>
<summary>Eheim (2)</summary>

|  | Modello | Potenza | Attività |
|---|---|---|---|
| <img src="../../equipment/items/eheim-thermocontrol-200/thumb.webp" width="48" alt=""> | thermocontrol 200 | 200 W | Visual inspection, Heater test, Heater cleaning |
| <img src="../../equipment/items/eheim-thermocontrol-300/thumb.webp" width="48" alt=""> | thermocontrol 300 | 300 W | Visual inspection, Heater test, Heater cleaning |

</details>

</details>

</details>

<details>
<summary><b>Attività di manutenzione</b> (106)</summary>

| Id | Attività | Periodicità | Icona |
|---|---|---|---|
| `ac_condensate_check` | Check condensate drain | 6 mesi (3-12) | mdi:water-outline |
| `ac_exchanger_clean` | Clean and disinfect indoor coils | annuale, 01/05 (-30 g) | mdi:spray |
| `ac_filters_clean` | Clean indoor unit filters | 1 mese (1-4) | mdi:air-filter |
| `ac_outdoor_clean` | Clean the outdoor unit | 6 mesi (3-12) | mdi:hvac |
| `ac_remote_batteries` | Replace remote control batteries | 2 anni (1-4) | mdi:battery |
| `ato_sensor_clean` | Level sensor cleaning | 1 mese (1-3) | mdi:water-plus |
| `boiler_service` | Boiler servicing | 1 anno | mdi:water-boiler |
| `carbon_replace` | Sostituire il carbone attivo | 4 settimane (2-9) | mdi:grain |
| `chiller_condenser_clean` | Condenser cleaning | 6 mesi (3-12) | mdi:snowflake |
| `chimney_sweep` | Chimney sweeping | 1 anno | mdi:fireplace |
| `co_detector_test` | Test CO detector | 1 mese (1-4) | mdi:molecule-co |
| `dishwasher_filter` | Dishwasher: clean the filter | 1 mese (1-4) | mdi:dishwasher |
| `dryer_condenser` | Dryer: clean the condenser | 1 mese (1-4) | mdi:tumble-dryer |
| `dusting` | Dusting and salt removal | 3 mesi (2-4) | mdi:broom |
| `expansion_vessel_check` | Check expansion vessel | 1 anno (1-2) | mdi:gauge-low |
| `fan_clean` | Fan cleaning | 3 mesi (1-6) | mdi:fan |
| `fridge_defrost` | Fridge: defrost and clean rear grille | 1 anno (1-2) | mdi:fridge-outline |
| `fridge_water_filter` | Fridge: replace water filter | 6 mesi (3-12) | mdi:fridge |
| `glass_clean` | Pulire i vetri | 7 giorni (3-21) | mdi:square-opacity |
| `gutters_clean` | Clean gutters | annuale, 15/11 (-30 g) | mdi:home-roof |
| `heat_pump_evaporator_clean` | Evaporator cleaning | 12 mesi (6-12) | mdi:heat-pump |
| `heater_clean` | Heater cleaning | 3 mesi (1-6) | mdi:spray-bottle |
| `heater_test` | Heater test | 1 mese (1-3) | mdi:thermometer-check |
| `heating_power_flush` | Power flush the heating circuit | 5 anni (2-10) | mdi:water-sync |
| `heating_pressure_check` | Check heating circuit pressure | 1 mese (1-4) | mdi:gauge |
| `heating_sludge_filter_clean` | Clean sludge / magnetic filter | annuale, 01/09 (-30 g) | mdi:magnet |
| `hood_carbon_filter` | Range hood: replace carbon filter | 6 mesi (3-12) | mdi:grain |
| `hood_grease_filter` | Range hood: clean grease filter | 1 mese (1-4) | mdi:stove |
| `hp_circuit_filter_clean` | Heat pump: clean the water circuit filter | 1 anno (1-2) | mdi:filter |
| `hp_outdoor_clean` | Heat pump: clean the outdoor unit | 6 mesi (3-12) | mdi:heat-pump-outline |
| `hvac_leak_check` | Refrigerant leak check | 1 anno (1-2) | mdi:gauge |
| `hvac_pro_service` | Professional service (heat pump / AC 4–70 kW) | 2 anni (1-4) | mdi:account-hard-hat |
| `icp_test` | Analisi ICP / test acqua in laboratorio | 3 mesi (1-6) | mdi:flask-outline |
| `irrigation_controller_batteries` | Irrigation: replace controller batteries | annuale, 01/04 (-30 g) | mdi:battery |
| `irrigation_prefilter` | Irrigation: clean the pre-filter | 1 mese (1-4) | mdi:sprinkler |
| `irrigation_restart` | Irrigation: restart | annuale, 01/04 (-30 g) | mdi:sprinkler-variant |
| `irrigation_winterize` | Irrigation: purge before frost | annuale, 01/11 (-30 g) | mdi:snowflake |
| `magnet_holder_clean` | Pulire il supporto magnetico e il fissaggio | 6 settimane (4-17) | mdi:magnet |
| `mower_blades` | Robot mower: replace blades | 2 mesi (1-4) | mdi:robot-mower |
| `mower_winterize` | Robot mower: winterize | annuale, 15/11 (-30 g) | mdi:robot-mower-outline |
| `needle_wheel_clean` | Pulire la girante ad aghi | 2 mesi (1-4) | mdi:fan |
| `pellet_stove_clean` | Pellet stove: empty ash pan, clean burn pot | 1 settimana (1-4) | mdi:fireplace |
| `pool_cartridge_clean` | Clean filter cartridge | 2 settimane (1-4) | mdi:filter |
| `pool_cover_clean` | Clean pool cover | annuale, 01/04 (-30 g) | mdi:window-shutter |
| `pool_dosing_strainer_replace` | Replace dosing pump strainer | 1 anno (1-2) | mdi:filter-outline |
| `pool_dosing_tube_replace` | Replace peristaltic tube | 1 anno (1-2) | mdi:pipe |
| `pool_ec_calibrate` | Calibrate EC probe | 3 mesi (1-6) | mdi:tune-variant |
| `pool_ec_clean` | Clean EC probe | 1 mese (1-4) | mdi:test-tube-empty |
| `pool_filter_backwash` | Filter backwash | 2 settimane (1-4) | mdi:filter |
| `pool_glass_replace` | Replace filter glass media | 10 anni (5-20) | mdi:grain |
| `pool_hp_condensate_check` | Check condensate drain | annuale, 01/04 (-30 g) | mdi:water-outline |
| `pool_hp_cover` | Fit the winter cover | annuale, 15/10 (-30 g) | mdi:umbrella-outline |
| `pool_hp_drain` | Drain the heat exchanger before winter | annuale, 15/10 (-30 g) | mdi:water-off |
| `pool_hp_fittings_check` | Check fittings, leaks and flow switch | annuale, 01/04 (-30 g) | mdi:pipe-leak |
| `pool_hp_flow_check` | Check flow rate and bypass setting | annuale, 01/04 (-30 g) | mdi:valve |
| `pool_hp_pro_check` | Professional check (refrigerant, electrical) | 2 anni (1-4) | mdi:account-hard-hat |
| `pool_orp_calibrate` | Calibrate ORP probe | 3 mesi (1-6) | mdi:tune-variant |
| `pool_orp_clean` | Clean ORP probe | 1 mese (1-4) | mdi:test-tube-empty |
| `pool_ph_calibrate` | Calibrate pH probe | 3 mesi (1-6) | mdi:tune-variant |
| `pool_ph_clean` | Clean pH probe | 1 mese (1-4) | mdi:test-tube-empty |
| `pool_prefilter_clean` | Pre-filter basket | 1 settimana (1-4) | mdi:filter |
| `pool_prefilter_seal_check` | Check pre-filter lid and seal | 6 mesi (3-12) | mdi:circle-outline |
| `pool_restart` | Pool restart | annuale, 15/04 (-30 g) | mdi:pool |
| `pool_robot_brushes_check` | Robot: check brushes and tracks | 6 mesi (3-12) | mdi:brush |
| `pool_robot_filter_clean` | Robot: clean the filter | 1 settimana (1-4) | mdi:robot-vacuum |
| `pool_salt_cell_descale` | Descale salt chlorinator cell | 3 mesi (1-6) | mdi:spray-bottle |
| `pool_salt_cell_replace` | Replace salt chlorinator cell | 5 anni (2-10) | mdi:battery-sync |
| `pool_sand_replace` | Replace filter sand | 5 anni (2-10) | mdi:grain |
| `pool_skimmer_baskets` | Empty skimmer baskets | 1 settimana (1-4) | mdi:basket-outline |
| `pool_water_analysis` | Full water analysis (TA, TH, stabilizer) | 1 mese (1-4) | mdi:test-tube |
| `pool_waterline_clean` | Clean the waterline | 2 settimane (1-4) | mdi:waves |
| `pool_winterize` | Pool winterizing | annuale, 15/10 (-30 g) | mdi:snowflake |
| `probe_calibrate` | Calibrare la sonda | 3 mesi (1-6) | mdi:tune-variant |
| `probe_clean` | Pulire la sonda | 2 mesi (1-4) | mdi:test-tube |
| `pump_clean` | Pump cleaning | 3 mesi (1-6) | mdi:pump |
| `pump_descale` | Decalcificare la pompa | 6 mesi (3-12) | mdi:spray-bottle |
| `radiators_bleed` | Bleed radiators | annuale, 01/10 (-30 g) | mdi:radiator |
| `rcd_test` | Test residual-current device | 6 mesi (3-12) | mdi:flash-alert |
| `reactor_media_replace` | Reactor media replacement | 3 mesi (1-6) | mdi:flask |
| `resin_replace` | Sostituire le resine | 2 mesi (1-4) | mdi:dots-hexagon |
| `rodi_filter_replace` | Sostituire i filtri RO/DI | 6 mesi (3-12) | mdi:water-opacity |
| `sand_vacuum` | Sifonare il letto di sabbia | 4 settimane (2-8) | mdi:vacuum |
| `skimmer_body_descale` | Decalcificare il corpo dello schiumatoio | 6 mesi (3-12) | mdi:spray-bottle |
| `skimmer_clean` | Skimmer cleaning | 1 settimana (1-4) | mdi:flask-empty-outline |
| `skimmer_cup_clean` | Pulire il bicchiere di raccolta | 2 settimane (1-4) | mdi:cup-water |
| `smoke_detector_battery` | Replace smoke detector batteries | 1 anno (1-2) | mdi:battery-alert |
| `smoke_detector_replace` | Replace smoke detector | 10 anni (5-20) | mdi:smoke-detector-variant |
| `smoke_detector_test` | Test smoke detectors | 1 mese (1-4) | mdi:smoke-detector |
| `sock_replace` | Cambiare il calzino filtrante | 7 giorni (3-21) | mdi:sack |
| `softener_salt_refill` | Softener salt | 4 settimane (1-8) | mdi:shaker-outline |
| `softener_service` | Softener servicing | 1 anno (1-2) | mdi:wrench |
| `strainer_clean` | Pulire il cestello di aspirazione | 6 settimane (3-9) | mdi:filter-variant |
| `sump_clean` | Pulire la sump | 3 mesi (1-6) | mdi:waves-arrow-right |
| `thermostat_batteries` | Replace thermostat and radiator valve batteries | annuale, 01/09 (-30 g) | mdi:battery-sync |
| `uv_lamp_replace` | UV lamp replacement | 12 mesi (6-12) | mdi:lightbulb-on |
| `uv_quartz_clean` | Quartz sleeve cleaning | 6 mesi (3-12) | mdi:spray-bottle |
| `venturi_clean` | Pulire il venturi e il tubo dell'aria | 4 settimane (2-8) | mdi:weather-windy |
| `visual_inspection` | Visual inspection | 1 mese (1-3) | mdi:eye |
| `vmc_filter_replace` | Ventilation filters | 6 mesi (3-12) | mdi:air-filter |
| `vmc_vent_clean` | Air vents cleaning | 12 mesi (6-12) | mdi:hvac |
| `washer_maintenance` | Washing machine: clean drain filter, run a maintenance cycle | 3 mesi (1-6) | mdi:washing-machine |
| `water_change` | Cambio d'acqua | 2 settimane (1-52) | mdi:water-sync |
| `water_filter_cartridge` | Replace water inlet filter cartridge | 6 mesi (3-12) | mdi:water-opacity |
| `water_heater_descale` | Water heater: descale and check anode | 2 anni (1-4) | mdi:water-boiler-alert |
| `water_heater_safety_valve` | Water heater: operate the safety group | 1 mese (1-4) | mdi:water-boiler |
| `wear_parts_replace` | Sostituire il kit di parti soggette a usura | 24 mesi (12-36) | mdi:cog-refresh |

</details>

<details>
<summary><b>Integratori</b> (120, 13 marche, per tipo e marca)</summary>

<details>
<summary><b>KH</b> (16)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Component 2+ |  |
|  | KH Buffer |  |
| <img src="../../supplements/items/aqua-forest-kh-plus/thumb.webp" width="48" alt=""> | KH Plus | +0.05 dkh KH |

</details>

<details>
<summary>ATI (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-1/thumb.webp" width="48" alt=""> | Essential Pro 1 |  |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Reef Code B | +0.084 dkh KH |

</details>

<details>
<summary>BRS (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Liquid alkalinity |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | B-Ionic Component 1 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Balling light KH |  |

</details>

<details>
<summary>LCA (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-kh-booster/thumb.webp" width="48" alt=""> | KH Booster |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-b/thumb.webp" width="48" alt=""> | Aragonite B |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-kh-alkalinity-foundation-b/thumb.webp" width="48" alt=""> | KH/Alkalinity (Foundation B) | +0.1 dkh KH |
|  | KH/Alkalinity (Powder) |  |

</details>

<details>
<summary>Seachem (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Reef Carbonate |  |
|  | Reef Fusion 2 | +0.123 dkh KH |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Balling B |  |
|  | Liquid Buffer |  |

</details>

</details>

<details>
<summary><b>Ca</b> (17)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/aqua-forest-ca-plus/thumb.webp" width="48" alt=""> | Ca Plus | +2.0 ppm Ca |
|  | Calcium |  |
|  | Component 1+ |  |

</details>

<details>
<summary>ATI (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-2/thumb.webp" width="48" alt=""> | Essential Pro 2 |  |

</details>

<details>
<summary>Brightwell (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Calcion | +1.514 ppm Ca |
|  | Liquid Reef |  |
|  | Reef Code A | +0.606 ppm Ca |

</details>

<details>
<summary>BRS (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Liquid Calcium |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | B-Ionic Component 2 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Balling light Ca |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-a/thumb.webp" width="48" alt=""> | Aragonite A |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-calcium-foundation-a/thumb.webp" width="48" alt=""> | Calcium (Foundation A) | +2.0 ppm Ca |
|  | Calcium (Powder) |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Reef Calcium | +0.48 ppm Ca |
|  | Reef Complete | +1.6 ppm Ca |
|  | Reef Fusion 1 | +1.0 ppm Ca |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Balling A |  |

</details>

</details>

<details>
<summary><b>Mg</b> (12)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Component 3+ |  |
|  | Magnesium |  |
| <img src="../../supplements/items/aqua-forest-mg-plus/thumb.webp" width="48" alt=""> | Mg Plus | +1.0 ppm Mg |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Hydrate - MG | +0.738 ppm Mg |

</details>

<details>
<summary>BRS (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Magnesium Mix |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | B-Ionic Magnesium |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Balling light Mg |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-c/thumb.webp" width="48" alt=""> | Aragonite C |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-magnesium-foundation-c/thumb.webp" width="48" alt=""> | Magnesium (Foundation C) | +1.0 ppm Mg |
|  | Magnesium (Powder) |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Balling C |  |
| <img src="../../supplements/items/tropic-marin-bio-magnesium/thumb.webp" width="48" alt=""> | Bio-Magnesium |  |

</details>

</details>

<details>
<summary><b>oligoelementi</b> (32)</summary>

<details>
<summary>Brightwell (5)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Ferrion | +0.038 ppm Fe |
|  | Koralcolor |  |
|  | Potassion | +0.795 ppm K |
|  | Replenish |  |
|  | Strontion |  |

</details>

<details>
<summary>BRS (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Part C |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Transition elements |  |

</details>

<details>
<summary>Fauna Marine (6)</summary>

|  | Integratore | 1 mL in 100 L |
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

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-iron-dtpa/thumb.webp" width="48" alt=""> | Iron DTPA |  |
| <img src="../../supplements/items/lca-micro-mix-premium/thumb.webp" width="48" alt=""> | Micro Mix Premium |  |
| <img src="../../supplements/items/lca-micro-mix-shrimp-safe/thumb.webp" width="48" alt=""> | Micro Mix Shrimp Safe |  |
| <img src="../../supplements/items/lca-np-free/thumb.webp" width="48" alt=""> | NP Free |  |
| <img src="../../supplements/items/lca-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.25 ppm K |

</details>

<details>
<summary>Quantum (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-kalium/thumb.webp" width="48" alt=""> | Bio Kalium |  |
| <img src="../../supplements/items/quantum-bio-metals/thumb.webp" width="48" alt=""> | Bio Metals |  |
| <img src="../../supplements/items/quantum-gbio-gen/thumb.webp" width="48" alt=""> | Gbio Gen |  |

</details>

<details>
<summary>Red Sea (5)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-bio-active-colors-d/thumb.webp" width="48" alt=""> | Bio Active (Colors D) |  |
| <img src="../../supplements/items/red-sea-iodine-colors-a/thumb.webp" width="48" alt=""> | Iodine (Colors A) | +0.03 ppm I |
| <img src="../../supplements/items/red-sea-iron-colors-c/thumb.webp" width="48" alt=""> | Iron (Colors C) | +0.02 ppm Fe |
| <img src="../../supplements/items/red-sea-potassium-colors-b/thumb.webp" width="48" alt=""> | Potassium (Colors B) | +1.75 ppm K |
| <img src="../../supplements/items/red-sea-reef-energy-plus/thumb.webp" width="48" alt=""> | Reef Energy Plus |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Reef Iodine |  |
|  | Reef Strontium |  |
|  | Reef Trace |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | A Element |  |
|  | K Element |  |
| <img src="../../supplements/items/tropic-marin-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.009 ppm K |

</details>

</details>

<details>
<summary><b>nutrienti</b> (13)</summary>

<details>
<summary>ESV (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Transition elements plus |  |

</details>

<details>
<summary>LCA (8)</summary>

|  | Integratore | 1 mL in 100 L |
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

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-no3po4-x/thumb.webp" width="48" alt=""> | NO3PO4-X |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Elimi-NP |  |
| <img src="../../supplements/items/tropic-marin-np-bacto-balance/thumb.webp" width="48" alt=""> | NP-Bacto-Balance |  |
|  | Plus-NP |  |

</details>

</details>

<details>
<summary><b>cibo</b> (7)</summary>

<details>
<summary>Brightwell (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | KoralAmino |  |
|  | Restore |  |

</details>

<details>
<summary>Fauna Marine (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Amin |  |
|  | Min S |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-enhance/thumb.webp" width="48" alt=""> | Bio enhance |  |

</details>

<details>
<summary>Seachem (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Reef Plus |  |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-amino-organic/thumb.webp" width="48" alt=""> | Amino Organic |  |

</details>

</details>

<details>
<summary><b>kit</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-program/thumb.webp" width="48" alt=""> | ReefCare |  |

</details>

</details>

<details>
<summary><b>salamoia</b> (1)</summary>

<details>
<summary>DIY (1)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/diy-brine/thumb.webp" width="48" alt=""> | Brine | salinità (200 g/L) |

</details>

</details>

<details>
<summary><b>altro</b> (21)</summary>

<details>
<summary>LCA (11)</summary>

|  | Integratore | 1 mL in 100 L |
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

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-part-1-calcium-magnesium/thumb.webp" width="48" alt=""> | Part 1: Calcium & Magnesium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-2-kh-alkalinity-ph-stabilizer/thumb.webp" width="48" alt=""> | Part 2: KH/Alkalinity &PH stabilizer |  |
| <img src="../../supplements/items/red-sea-reefcare-part-3-iodine-potassium/thumb.webp" width="48" alt=""> | Part 3: Iodine & Potassium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-4-iron-bioactive-elements/thumb.webp" width="48" alt=""> | Part 4: Iron & Bioactive elements |  |

</details>

<details>
<summary>Triton (4)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
|  | Core7 elements 1 |  |
|  | Core7 elements 2 |  |
|  | Core7 elements 3A |  |
|  | Core7 elements 3B |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Integratore | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-all-for-reef/thumb.webp" width="48" alt=""> | All-For-Reef |  |
| <img src="../../supplements/items/tropic-marin-carbo-calcium/thumb.webp" width="48" alt=""> | Carbo Calcium |  |

</details>

</details>

</details>

<details>
<summary><b>Parametri dell'acqua</b> (20, per categoria)</summary>

<details>
<summary><b>fisico</b> (5)</summary>

| Simbolo | Parametro | Unità | Intervallo reef |
|---|---|---|---|
| O2 | Dissolved oxygen | mg/L | 6-9 (7) |
| ORP | ORP | mV | 300-450 (380) |
| pH | pH | pH | 7.8-8.4 (8.2) |
| Sal | Salinity | ppt | 33-35 (35) |
| T | Temperature | °C | 24-27 (25.5) |

</details>

<details>
<summary><b>luce</b> (3)</summary>

| Simbolo | Parametro | Unità | Intervallo reef |
|---|---|---|---|
| CCT | Colour temperature | K |  |
| Lux | Illuminance | lx |  |
| PAR | PAR | µmol/s·m² |  |

</details>

<details>
<summary><b>alcalinità</b> (1)</summary>

| Simbolo | Parametro | Unità | Intervallo reef |
|---|---|---|---|
| KH | Alkalinity | dKH | 7-8.5 (8) |

</details>

<details>
<summary><b>elemento maggiore</b> (2)</summary>

| Simbolo | Parametro | Unità | Intervallo reef |
|---|---|---|---|
| Ca | Calcium | ppm | 410-450 (430) |
| Mg | Magnesium | ppm | 1250-1400 (1340) |

</details>

<details>
<summary><b>elemento minore</b> (2)</summary>

| Simbolo | Parametro | Unità | Intervallo reef |
|---|---|---|---|
| K | Potassium | ppm | 380-420 (400) |
| Sr | Strontium | ppm | 8-10 (9) |

</details>

<details>
<summary><b>oligoelemento</b> (2)</summary>

| Simbolo | Parametro | Unità | Intervallo reef |
|---|---|---|---|
| I | Iodine | ppb | 40-80 (60) |
| Fe | Iron | ppb | 5-20 (5) |

</details>

<details>
<summary><b>nutriente</b> (5)</summary>

| Simbolo | Parametro | Unità | Intervallo reef |
|---|---|---|---|
| NH3 | Ammonia (free) | ppm | 0-0.02 (0) |
| NH4 | Ammonium | ppm | 0-0.1 (0) |
| NO3 | Nitrate | ppm | 1-10 (5) |
| NO2 | Nitrite | ppm | 0-0.05 (0) |
| PO4 | Phosphate | ppm | 0.02-0.1 (0.05) |

</details>

</details>

<details>
<summary><b>Test dell'acqua</b> (12, 3 marche, per parametro e marca)</summary>

<details>
<summary><b>KH</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Marine KH Test | KH (titolazione) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Reef Foundation Pro Alkalinity Test | KH (titolazione) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | KH/Alkalinity Profi Test | KH (titolazione) |

</details>

</details>

<details>
<summary><b>Ca</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Marine Calcium Test | Ca (titolazione) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Reef Foundation Pro Calcium Test | Ca (titolazione) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Calcium Profi Test | Ca (titolazione) |

</details>

</details>

<details>
<summary><b>Mg</b> (2)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Reef Foundation Pro Magnesium Test | Mg (titolazione) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Mg Profi Test | Mg (titolazione) |

</details>

</details>

<details>
<summary><b>K</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Kalium Potassium Test (colour 2) | K (titolazione) |

</details>

</details>

<details>
<summary><b>NO3</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Nitrate Test Kit | NO3 (lettura diretta) |

</details>

</details>

<details>
<summary><b>I</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Marine Iodine Test | I (lettura diretta) |

</details>

</details>

<details>
<summary><b>no2</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parametri |
|---|---|---|
|  | Nitrite Test Kit | no2 (lettura diretta) |

</details>

</details>

</details>

<!-- catalog:end -->

## Licenza

Dati e immagini del catalogo: CC BY 4.0. Script: MIT. Vedere [LICENSE.md](../../LICENSE.md).
