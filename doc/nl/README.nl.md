# reeftech-catalog
> <a href="https://elwinmage.github.io/elwintech/nl/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Onderdeel van [**ElwinTech**](https://elwinmage.github.io/elwintech/nl/) — het hele huis in Home Assistant, met zijn geanimeerde 3D-weergave: gebouw, water, aquarium, onderhoud en infrastructuur.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reeftech-catalog.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/reeftech-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/reeftech-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/blob/main/LICENSE.md)

**Beschikbare talen:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](README.nl.md)

Gegevenscatalogus van het ReefTech-ecosysteem: niet-verbonden apparatuur met haar
onderhoudstaken, doseersupplementen, referentieparameters en watertests. Een verwarmingsmodel of een nieuw
supplement toevoegen is een pull request hier, geen nieuwe release van de integraties of van
de kaarten.

| Sectie | Inhoud | Gedownload door | Getoond door |
|---|---|---|---|
| `equipment` | takenbibliotheek, apparatuurcategorieën (generieke afbeelding en taken), apparatuurmodellen | [reef_maintenance](https://github.com/Elwinmage/ha-reef-maintenance-component) (bereik `aquarium`), [maintenance_hub](https://github.com/Elwinmage/ha-maintenance-hub) (alle bereiken) | ha-reef-card (RSPower-stopcontacten, onderhoudsweergave), kaart van de maintenance hub |
| `supplements` | supplementen, afbeeldingen van de flessen, doseergegevens | [redsea](https://github.com/Elwinmage/ha-reefbeat-component) | ha-reef-card (ReefDose) |
| `parameters` | waterparameters: eenheid, referentiebereik en, voor de parameters die ReefDose kan regelen, de `regulation`-gegevens (tolerantie, grootste dagelijkse correctie, stap) | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component) | ha-reef-card (rifparameters, ReefDose) |
| `water_tests` | watertestkits en elektronische meters, met de omrekentabellen van hun titraties en de kleurvlakken van hun kleurenkaarten | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component), [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter-firmware) | ha-reef-card (ReefDose) |

De kaarten gaan nooit het netwerk op: de integraties downloaden de releases, controleren
ze, bewaren ze onder `<config>` en bieden ze lokaal aan, met een ingebouwde
momentopname voor hun eerste start en voor offline-installaties. De integratiekant
wordt één keer geschreven in [`client/`](../../client) en door
`scripts/sync_client.py` naar elke integratie gekopieerd. Zie [doc/consumers.md](../../doc/consumers.md).

## Indeling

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

Een bestands- of mapnaam is de id van het item. Id's zijn **stabiel**: de
configuraties van gebruikers verwijzen ernaar, dus een item wordt nooit hernoemd, alleen verwijderd.

## Parameters

Een parameter heeft een weergave-`unit`, een referentiebereik `range` (`min`, `low`, `optimal`,
`high`, `max`) en, wanneer ReefDose hem kan regelen, een `regulation`-blok in die
eenheid: `tolerance` (afwijking van het doel waaronder niets wordt gecorrigeerd),
`max_rate` (grootste correctie per dag) en `step`. Het standaarddoel is
`range.optimal`; een parameter zonder `regulation` wordt niet voor regeling
aangeboden. Sporenelementen staan in ppb (jodium, ijzer).

## Watertests

Een item is een product (een kit, een elektronische meter) dat één `parameter`
uit de parametercatalogus meet, in de eenheid van die parameter (één test, vanwege het formaat
in de lijst `tests` bewaard). Een kit die meerdere parameters test, is één
item per parameter; twee bereiken van dezelfde parameter zijn twee items.

- `method: direct`: de waarde wordt afgelezen (meter, kleurkaart). Een optionele
  `range` zegt wat de test kan aflezen.
- `reaction_time_s` (optioneel): seconden wachttijd tussen het laatste reagens
  en het aflezen, volgens de handleiding van de kit. Kleurlezers gebruiken dit
  voor hun reactietimers.
- `method: titration`: de gebruiker telt het gebruikte reagens (`ml` of `drops`) en
  de `table` van de fabrikant (punten `amount -> value`) zet dat om in een waarde;
  tussen twee punten wordt lineair geïnterpoleerd, buiten de tabel
  wordt niets geëxtrapoleerd. Het afleesbare bereik volgt uit de tabel.
- De tabellen komen uit de handleidingen van de fabrikanten; `verified: true` vereist een `source`.
  Een niet-geverifieerde test kan worden gebruikt: de kaart toont een waarschuwing dat de tabel niet
  is gecontroleerd.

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

`client/catalog_conversion.py` doet de omrekening voor de afnemers.

## Apparatuur

- **Bereiken** (`aquarium`, `pool`, `home`) zeggen waar een apparaat thuishoort.
  reef_maintenance houdt de `aquarium`-items bij, maintenance_hub houdt ze allemaal bij.
- Een **categorie** werkt op zichzelf: een apparaat dat aan „verwarming” is gekoppeld, krijgt al
  een afbeelding en de gebruikelijke verwarmingstaken. Een **model** verfijnt dat alleen (eigen afbeelding,
  nominaal vermogen, andere intervallen).
- **Taken** zijn gedeelde sjablonen (`equipment/tasks/`) met namen en
  beschrijvingen in elke taal. Categorieën en modellen verwijzen ernaar en mogen
  `schedule` en `regulatory` overschrijven. Een model behoudt de taken van zijn categorie, tenzij
  `inherit_maintenance` `false` is.
- **Intervallen** zijn ofwel `interval` (eenheid `days`/`weeks`/`months`/`years`,
  met een standaardwaarde en de grenzen waarbinnen de gebruiker mag kiezen), ofwel `seasonal`
  (jaarlijkse ankerdatum, taak vervalt `window_days` ervoor).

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

## Supplementen

De 95 supplementen van ha-reef-card (12 merken, met de afbeeldingen van hun flessen) staan
hier; de kaart bevat ze zelf niet meer.

- `uid`: uid van de Red Sea-cloud (de kaart en redsea zoeken supplementen daarmee op);
  `fullname`: `<merk> - <naam>` zoals de ReefBeat-bibliotheek hem kent. Beide zijn
  uniek en veranderen nooit.
- `name` is de productnaam zoals gedrukt (niet vertaald); `display_name` en
  `short_name` zijn de labels van de doseerkop en van de flesafbeelding.
- `sizes`: flesformaten in mL die voor het volume van het reservoir worden aangeboden.
- `kind`: `kh`, `ca`, `mg`, `trace`, `nutrient`, `food`, `bundle`, `brine`,
  `other`.
- `bundle` (alleen soort `bundle`): de onderdelen ervan, elk een ander supplement uit de
  catalogus, met een plaats en een doseerverhouding ten opzichte van onderdeel 1 (Red Sea ReefCare).
- `effects`: stijging van een parameter voor **1 mL in 100 L**, gebruikt door het automatische
  doseervoorstel. Waarden buiten plausibele grenzen worden door de controles geweigerd.
- `verified`: doseergegevens getoetst aan de fabrikant, met een `source`.
  Niet-geverifieerde effecten worden nooit voor automatische voorstellen gebruikt.
- `brine` (zelfgemaakte pekel) is de enige soort met `concentration_g_l` en de enige
  die de saliniteitsregeling mag aansturen (`"regulation": ["salinity"]`); de
  stijging wordt uit de concentratie berekend, dus er zijn geen `effects`.

## Releases

*Actions → Release* publiceert één sectie of beide (`all`, de standaard), met
een versie zoals `2026.11.0`. Elke sectie houdt haar eigen releases; met `all` wordt een
sectie zonder wijziging sinds haar vorige release overgeslagen.
`min_integration` krijgt één lijst voor beide secties (`redsea=2.1.0
reef_maintenance=0.3.0`), waarbij elke sectie haar eigen afnemers houdt.

- `<section>-<version>`: de archieven van de gewijzigde items, het manifest
  en de notities. Ongewijzigde items blijven verwijzen naar de release die ze heeft gebouwd,
  zodat de integraties alleen downloaden wat gewijzigd is. **Verwijder nooit een release met
  versienummer.**
- `<section>-latest`: alleen het huidige `manifest.json`, op een vaste URL.

Elke release bevat ook `schema.zip`: de JSON-schema's van de sectie (alleen
gegevens, nooit code), waarnaar het record `schema` van het manifest verwijst. Hulpmiddelen die
de catalogus bewerken, toetsen hun concepten aan de schema's van de release die de
integraties hebben geïnstalleerd; de integraties die de items lezen, negeren dit.

Voer na een release `sync_client.py` uit, zodat de volgende versie van elke
integratie een actuele ingebouwde momentopname meelevert.

Het manifest geeft per item de soort, de bereiken, het archief, de sha256, de grootte en de
versie die het het laatst heeft gewijzigd, plus de oudste versie van elke integratie die
de sectie kan lezen (`min_integration`).

## Controles

```
pip install -r requirements.txt
pre-commit install                  # same checks as the CI, before each commit
python scripts/validate.py          # errors fail, warnings are listed
python scripts/validate.py --strict # warnings fail too
python scripts/readme_catalog.py    # refresh the lists of the READMEs (the CI does it after a merge)
pytest --cov=scripts --cov=client
python scripts/sync_client.py --base .. [--check]  # refresh the integrations' copies
```

Waarschuwingen betreffen ontbrekende vertalingen van taken en apparatuur (`en` is
verplicht, `fr de es it pl pt` worden verwacht), ontbrekende afbeeldingen en niet-geverifieerde
doseergegevens. Zie
[CONTRIBUTING.md](../../CONTRIBUTING.md) om een item toe te voegen.

## Inhoud van de catalogus

De lijsten hieronder worden door `scripts/readme_catalog.py` uit de catalogus
zelf geschreven. De workflow *README lists* ververst ze na elke merge op `main`,
zodat een pull request alleen de map van zijn item toevoegt.

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Apparatuurcategorieën</b> (43)</summary>

|  | Id | Categorie | Bereiken | Standaardtaken |
|---|---|---|---|---|
|  | `air_conditioner` | Air conditioner | home | Clean indoor unit filters, Clean and disinfect indoor coils, Clean the outdoor unit, Check condensate drain, Replace remote control batteries, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
|  | `aquarium` | Aquarium (routine) | aquarium | Water change, Clean the glass, ICP / water lab test, Replace RO/DI filters, Clean the sump, Vacuum sand bed |
|  | `ato_pump` | Top-off pump | aquarium | Level sensor cleaning, Pump cleaning |
|  | `boiler` | Boiler | home | Boiler servicing, Chimney sweeping, Check heating circuit pressure, Check expansion vessel |
|  | `chiller` | Chiller | aquarium | Condenser cleaning |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | `circulation_pump` | Circulation pump | aquarium | Pump cleaning, Clean magnet holder and mount, Descale pump, Replace wear parts kit |
|  | `co_detector` | Carbon monoxide detector | home | Test CO detector |
|  | `dishwasher` | Dishwasher | home | Dishwasher: clean the filter |
|  | `dryer` | Tumble dryer | home | Dryer: clean the condenser |
|  | `electrical_panel` | Electrical panel | home | Test residual-current device |
|  | `fan` | Cooling fan | aquarium | Fan cleaning |
|  | `fireplace` | Fireplace or stove | home | Chimney sweeping |
|  | `fridge` | Fridge | home | Fridge: defrost and clean rear grille, Fridge: replace water filter |
|  | `heat_pump` | Heat pump | home | Evaporator cleaning, Heat pump: clean the outdoor unit, Heat pump: clean the water circuit filter, Check heating circuit pressure, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
| <img src="../../equipment/categories/heater/thumb.webp" width="48" alt=""> | `heater` | Heater | aquarium | Visual inspection, Heater test, Heater cleaning |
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
|  | `return_pump` | Return pump | aquarium | Clean suction strainer, Pump cleaning, Descale pump, Replace wear parts kit |
|  | `robot_mower` | Robot mower | home | Robot mower: replace blades, Robot mower: winterize |
| <img src="../../equipment/categories/skimmer/thumb.webp" width="48" alt=""> | `skimmer` | Protein skimmer | aquarium | Clean collection cup, Clean venturi and air line, Clean needle wheel, Descale skimmer body, Replace wear parts kit |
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
<summary><b>Apparatuurmodellen</b> (7, per categorie en merk)</summary>

<details>
<summary><b>Circulation pump</b> (4)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Model | Vermogen | Taken |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | SLW / MLW / SCP / SOW |  | Pump cleaning, Clean magnet holder and mount, Descale pump, Replace wear parts kit |

</details>

<details>
<summary>Tunze (3)</summary>

|  | Model | Vermogen | Taken |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Silence / Silence PRO |  | Clean suction strainer, Pump cleaning, Descale pump, Replace wear parts kit |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle nanostream |  | Pump cleaning, Clean magnet holder and mount, Descale pump, Replace wear parts kit |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle stream / stream 3 |  | Pump cleaning, Clean magnet holder and mount, Descale pump, Replace wear parts kit |

</details>

</details>

<details>
<summary><b>Heater</b> (2)</summary>

<details>
<summary>Eheim (2)</summary>

|  | Model | Vermogen | Taken |
|---|---|---|---|
| <img src="../../equipment/items/eheim-thermocontrol-200/thumb.webp" width="48" alt=""> | thermocontrol 200 | 200 W | Visual inspection, Heater test, Heater cleaning |
| <img src="../../equipment/items/eheim-thermocontrol-300/thumb.webp" width="48" alt=""> | thermocontrol 300 | 300 W | Visual inspection, Heater test, Heater cleaning |

</details>

</details>

<details>
<summary><b>Return pump</b> (1)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Model | Vermogen | Taken |
|---|---|---|---|
|  | DCP / MDP |  | Clean suction strainer, Pump cleaning, Descale pump, Replace wear parts kit |

</details>

</details>

</details>

<details>
<summary><b>Onderhoudstaken</b> (106)</summary>

| Id | Taak | Interval | Pictogram |
|---|---|---|---|
| `ac_condensate_check` | Check condensate drain | 6 maanden (3-12) | mdi:water-outline |
| `ac_exchanger_clean` | Clean and disinfect indoor coils | jaarlijks, 01/05 (-30 d) | mdi:spray |
| `ac_filters_clean` | Clean indoor unit filters | 1 maand (1-4) | mdi:air-filter |
| `ac_outdoor_clean` | Clean the outdoor unit | 6 maanden (3-12) | mdi:hvac |
| `ac_remote_batteries` | Replace remote control batteries | 2 jaar (1-4) | mdi:battery |
| `ato_sensor_clean` | Level sensor cleaning | 1 maand (1-3) | mdi:water-plus |
| `boiler_service` | Boiler servicing | 1 jaar | mdi:water-boiler |
| `carbon_replace` | Replace activated carbon | 4 weken (2-9) | mdi:grain |
| `chiller_condenser_clean` | Condenser cleaning | 6 maanden (3-12) | mdi:snowflake |
| `chimney_sweep` | Chimney sweeping | 1 jaar | mdi:fireplace |
| `co_detector_test` | Test CO detector | 1 maand (1-4) | mdi:molecule-co |
| `dishwasher_filter` | Dishwasher: clean the filter | 1 maand (1-4) | mdi:dishwasher |
| `dryer_condenser` | Dryer: clean the condenser | 1 maand (1-4) | mdi:tumble-dryer |
| `dusting` | Dusting and salt removal | 3 maanden (2-4) | mdi:broom |
| `expansion_vessel_check` | Check expansion vessel | 1 jaar (1-2) | mdi:gauge-low |
| `fan_clean` | Fan cleaning | 3 maanden (1-6) | mdi:fan |
| `fridge_defrost` | Fridge: defrost and clean rear grille | 1 jaar (1-2) | mdi:fridge-outline |
| `fridge_water_filter` | Fridge: replace water filter | 6 maanden (3-12) | mdi:fridge |
| `glass_clean` | Clean the glass | 7 dagen (3-21) | mdi:square-opacity |
| `gutters_clean` | Clean gutters | jaarlijks, 15/11 (-30 d) | mdi:home-roof |
| `heat_pump_evaporator_clean` | Evaporator cleaning | 12 maanden (6-12) | mdi:heat-pump |
| `heater_clean` | Heater cleaning | 3 maanden (1-6) | mdi:spray-bottle |
| `heater_test` | Heater test | 1 maand (1-3) | mdi:thermometer-check |
| `heating_power_flush` | Power flush the heating circuit | 5 jaar (2-10) | mdi:water-sync |
| `heating_pressure_check` | Check heating circuit pressure | 1 maand (1-4) | mdi:gauge |
| `heating_sludge_filter_clean` | Clean sludge / magnetic filter | jaarlijks, 01/09 (-30 d) | mdi:magnet |
| `hood_carbon_filter` | Range hood: replace carbon filter | 6 maanden (3-12) | mdi:grain |
| `hood_grease_filter` | Range hood: clean grease filter | 1 maand (1-4) | mdi:stove |
| `hp_circuit_filter_clean` | Heat pump: clean the water circuit filter | 1 jaar (1-2) | mdi:filter |
| `hp_outdoor_clean` | Heat pump: clean the outdoor unit | 6 maanden (3-12) | mdi:heat-pump-outline |
| `hvac_leak_check` | Refrigerant leak check | 1 jaar (1-2) | mdi:gauge |
| `hvac_pro_service` | Professional service (heat pump / AC 4–70 kW) | 2 jaar (1-4) | mdi:account-hard-hat |
| `icp_test` | ICP / water lab test | 3 maanden (1-6) | mdi:flask-outline |
| `irrigation_controller_batteries` | Irrigation: replace controller batteries | jaarlijks, 01/04 (-30 d) | mdi:battery |
| `irrigation_prefilter` | Irrigation: clean the pre-filter | 1 maand (1-4) | mdi:sprinkler |
| `irrigation_restart` | Irrigation: restart | jaarlijks, 01/04 (-30 d) | mdi:sprinkler-variant |
| `irrigation_winterize` | Irrigation: purge before frost | jaarlijks, 01/11 (-30 d) | mdi:snowflake |
| `magnet_holder_clean` | Clean magnet holder and mount | 6 weken (4-17) | mdi:magnet |
| `mower_blades` | Robot mower: replace blades | 2 maanden (1-4) | mdi:robot-mower |
| `mower_winterize` | Robot mower: winterize | jaarlijks, 15/11 (-30 d) | mdi:robot-mower-outline |
| `needle_wheel_clean` | Clean needle wheel | 2 maanden (1-4) | mdi:fan |
| `pellet_stove_clean` | Pellet stove: empty ash pan, clean burn pot | 1 week (1-4) | mdi:fireplace |
| `pool_cartridge_clean` | Clean filter cartridge | 2 weken (1-4) | mdi:filter |
| `pool_cover_clean` | Clean pool cover | jaarlijks, 01/04 (-30 d) | mdi:window-shutter |
| `pool_dosing_strainer_replace` | Replace dosing pump strainer | 1 jaar (1-2) | mdi:filter-outline |
| `pool_dosing_tube_replace` | Replace peristaltic tube | 1 jaar (1-2) | mdi:pipe |
| `pool_ec_calibrate` | Calibrate EC probe | 3 maanden (1-6) | mdi:tune-variant |
| `pool_ec_clean` | Clean EC probe | 1 maand (1-4) | mdi:test-tube-empty |
| `pool_filter_backwash` | Filter backwash | 2 weken (1-4) | mdi:filter |
| `pool_glass_replace` | Replace filter glass media | 10 jaar (5-20) | mdi:grain |
| `pool_hp_condensate_check` | Check condensate drain | jaarlijks, 01/04 (-30 d) | mdi:water-outline |
| `pool_hp_cover` | Fit the winter cover | jaarlijks, 15/10 (-30 d) | mdi:umbrella-outline |
| `pool_hp_drain` | Drain the heat exchanger before winter | jaarlijks, 15/10 (-30 d) | mdi:water-off |
| `pool_hp_fittings_check` | Check fittings, leaks and flow switch | jaarlijks, 01/04 (-30 d) | mdi:pipe-leak |
| `pool_hp_flow_check` | Check flow rate and bypass setting | jaarlijks, 01/04 (-30 d) | mdi:valve |
| `pool_hp_pro_check` | Professional check (refrigerant, electrical) | 2 jaar (1-4) | mdi:account-hard-hat |
| `pool_orp_calibrate` | Calibrate ORP probe | 3 maanden (1-6) | mdi:tune-variant |
| `pool_orp_clean` | Clean ORP probe | 1 maand (1-4) | mdi:test-tube-empty |
| `pool_ph_calibrate` | Calibrate pH probe | 3 maanden (1-6) | mdi:tune-variant |
| `pool_ph_clean` | Clean pH probe | 1 maand (1-4) | mdi:test-tube-empty |
| `pool_prefilter_clean` | Pre-filter basket | 1 week (1-4) | mdi:filter |
| `pool_prefilter_seal_check` | Check pre-filter lid and seal | 6 maanden (3-12) | mdi:circle-outline |
| `pool_restart` | Pool restart | jaarlijks, 15/04 (-30 d) | mdi:pool |
| `pool_robot_brushes_check` | Robot: check brushes and tracks | 6 maanden (3-12) | mdi:brush |
| `pool_robot_filter_clean` | Robot: clean the filter | 1 week (1-4) | mdi:robot-vacuum |
| `pool_salt_cell_descale` | Descale salt chlorinator cell | 3 maanden (1-6) | mdi:spray-bottle |
| `pool_salt_cell_replace` | Replace salt chlorinator cell | 5 jaar (2-10) | mdi:battery-sync |
| `pool_sand_replace` | Replace filter sand | 5 jaar (2-10) | mdi:grain |
| `pool_skimmer_baskets` | Empty skimmer baskets | 1 week (1-4) | mdi:basket-outline |
| `pool_water_analysis` | Full water analysis (TA, TH, stabilizer) | 1 maand (1-4) | mdi:test-tube |
| `pool_waterline_clean` | Clean the waterline | 2 weken (1-4) | mdi:waves |
| `pool_winterize` | Pool winterizing | jaarlijks, 15/10 (-30 d) | mdi:snowflake |
| `probe_calibrate` | Calibrate probe | 3 maanden (1-6) | mdi:tune-variant |
| `probe_clean` | Clean probe | 2 maanden (1-4) | mdi:test-tube |
| `pump_clean` | Pump cleaning | 3 maanden (1-6) | mdi:pump |
| `pump_descale` | Descale pump | 6 maanden (3-12) | mdi:spray-bottle |
| `radiators_bleed` | Bleed radiators | jaarlijks, 01/10 (-30 d) | mdi:radiator |
| `rcd_test` | Test residual-current device | 6 maanden (3-12) | mdi:flash-alert |
| `reactor_media_replace` | Reactor media replacement | 3 maanden (1-6) | mdi:flask |
| `resin_replace` | Replace resins | 2 maanden (1-4) | mdi:dots-hexagon |
| `rodi_filter_replace` | Replace RO/DI filters | 6 maanden (3-12) | mdi:water-opacity |
| `sand_vacuum` | Vacuum sand bed | 4 weken (2-8) | mdi:vacuum |
| `skimmer_body_descale` | Descale skimmer body | 6 maanden (3-12) | mdi:spray-bottle |
| `skimmer_clean` | Skimmer cleaning | 1 week (1-4) | mdi:flask-empty-outline |
| `skimmer_cup_clean` | Clean collection cup | 2 weken (1-4) | mdi:cup-water |
| `smoke_detector_battery` | Replace smoke detector batteries | 1 jaar (1-2) | mdi:battery-alert |
| `smoke_detector_replace` | Replace smoke detector | 10 jaar (5-20) | mdi:smoke-detector-variant |
| `smoke_detector_test` | Test smoke detectors | 1 maand (1-4) | mdi:smoke-detector |
| `sock_replace` | Replace filter sock | 7 dagen (3-21) | mdi:sack |
| `softener_salt_refill` | Softener salt | 4 weken (1-8) | mdi:shaker-outline |
| `softener_service` | Softener servicing | 1 jaar (1-2) | mdi:wrench |
| `strainer_clean` | Clean suction strainer | 6 weken (3-9) | mdi:filter-variant |
| `sump_clean` | Clean the sump | 3 maanden (1-6) | mdi:waves-arrow-right |
| `thermostat_batteries` | Replace thermostat and radiator valve batteries | jaarlijks, 01/09 (-30 d) | mdi:battery-sync |
| `uv_lamp_replace` | UV lamp replacement | 12 maanden (6-12) | mdi:lightbulb-on |
| `uv_quartz_clean` | Quartz sleeve cleaning | 6 maanden (3-12) | mdi:spray-bottle |
| `venturi_clean` | Clean venturi and air line | 4 weken (2-8) | mdi:weather-windy |
| `visual_inspection` | Visual inspection | 1 maand (1-3) | mdi:eye |
| `vmc_filter_replace` | Ventilation filters | 6 maanden (3-12) | mdi:air-filter |
| `vmc_vent_clean` | Air vents cleaning | 12 maanden (6-12) | mdi:hvac |
| `washer_maintenance` | Washing machine: clean drain filter, run a maintenance cycle | 3 maanden (1-6) | mdi:washing-machine |
| `water_change` | Water change | 2 weken (1-52) | mdi:water-sync |
| `water_filter_cartridge` | Replace water inlet filter cartridge | 6 maanden (3-12) | mdi:water-opacity |
| `water_heater_descale` | Water heater: descale and check anode | 2 jaar (1-4) | mdi:water-boiler-alert |
| `water_heater_safety_valve` | Water heater: operate the safety group | 1 maand (1-4) | mdi:water-boiler |
| `wear_parts_replace` | Replace wear parts kit | 24 maanden (12-36) | mdi:cog-refresh |

</details>

<details>
<summary><b>Supplementen</b> (120, 13 merken, per soort en merk)</summary>

<details>
<summary><b>KH</b> (16)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Component 2+ |  |
|  | KH Buffer |  |
| <img src="../../supplements/items/aqua-forest-kh-plus/thumb.webp" width="48" alt=""> | KH Plus | +0.05 dkh KH |

</details>

<details>
<summary>ATI (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-1/thumb.webp" width="48" alt=""> | Essential Pro 1 |  |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Reef Code B | +0.084 dkh KH |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Liquid alkalinity |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | B-Ionic Component 1 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Balling light KH |  |

</details>

<details>
<summary>LCA (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-kh-booster/thumb.webp" width="48" alt=""> | KH Booster |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-b/thumb.webp" width="48" alt=""> | Aragonite B |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-kh-alkalinity-foundation-b/thumb.webp" width="48" alt=""> | KH/Alkalinity (Foundation B) | +0.1 dkh KH |
|  | KH/Alkalinity (Powder) |  |

</details>

<details>
<summary>Seachem (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Reef Carbonate |  |
|  | Reef Fusion 2 | +0.123 dkh KH |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Balling B |  |
|  | Liquid Buffer |  |

</details>

</details>

<details>
<summary><b>Ca</b> (17)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/aqua-forest-ca-plus/thumb.webp" width="48" alt=""> | Ca Plus | +2.0 ppm Ca |
|  | Calcium |  |
|  | Component 1+ |  |

</details>

<details>
<summary>ATI (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-2/thumb.webp" width="48" alt=""> | Essential Pro 2 |  |

</details>

<details>
<summary>Brightwell (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Calcion | +1.514 ppm Ca |
|  | Liquid Reef |  |
|  | Reef Code A | +0.606 ppm Ca |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Liquid Calcium |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | B-Ionic Component 2 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Balling light Ca |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-a/thumb.webp" width="48" alt=""> | Aragonite A |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-calcium-foundation-a/thumb.webp" width="48" alt=""> | Calcium (Foundation A) | +2.0 ppm Ca |
|  | Calcium (Powder) |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Reef Calcium | +0.48 ppm Ca |
|  | Reef Complete | +1.6 ppm Ca |
|  | Reef Fusion 1 | +1.0 ppm Ca |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Balling A |  |

</details>

</details>

<details>
<summary><b>Mg</b> (12)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Component 3+ |  |
|  | Magnesium |  |
| <img src="../../supplements/items/aqua-forest-mg-plus/thumb.webp" width="48" alt=""> | Mg Plus | +1.0 ppm Mg |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Hydrate - MG | +0.738 ppm Mg |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Magnesium Mix |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | B-Ionic Magnesium |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Balling light Mg |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-c/thumb.webp" width="48" alt=""> | Aragonite C |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-magnesium-foundation-c/thumb.webp" width="48" alt=""> | Magnesium (Foundation C) | +1.0 ppm Mg |
|  | Magnesium (Powder) |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Balling C |  |
| <img src="../../supplements/items/tropic-marin-bio-magnesium/thumb.webp" width="48" alt=""> | Bio-Magnesium |  |

</details>

</details>

<details>
<summary><b>sporenelementen</b> (32)</summary>

<details>
<summary>Brightwell (5)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Ferrion | +0.038 ppm Fe |
|  | Koralcolor |  |
|  | Potassion | +0.795 ppm K |
|  | Replenish |  |
|  | Strontion |  |

</details>

<details>
<summary>BRS (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Part C |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Transition elements |  |

</details>

<details>
<summary>Fauna Marine (6)</summary>

|  | Supplement | 1 mL in 100 L |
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

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-iron-dtpa/thumb.webp" width="48" alt=""> | Iron DTPA |  |
| <img src="../../supplements/items/lca-micro-mix-premium/thumb.webp" width="48" alt=""> | Micro Mix Premium |  |
| <img src="../../supplements/items/lca-micro-mix-shrimp-safe/thumb.webp" width="48" alt=""> | Micro Mix Shrimp Safe |  |
| <img src="../../supplements/items/lca-np-free/thumb.webp" width="48" alt=""> | NP Free |  |
| <img src="../../supplements/items/lca-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.25 ppm K |

</details>

<details>
<summary>Quantum (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-kalium/thumb.webp" width="48" alt=""> | Bio Kalium |  |
| <img src="../../supplements/items/quantum-bio-metals/thumb.webp" width="48" alt=""> | Bio Metals |  |
| <img src="../../supplements/items/quantum-gbio-gen/thumb.webp" width="48" alt=""> | Gbio Gen |  |

</details>

<details>
<summary>Red Sea (5)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-bio-active-colors-d/thumb.webp" width="48" alt=""> | Bio Active (Colors D) |  |
| <img src="../../supplements/items/red-sea-iodine-colors-a/thumb.webp" width="48" alt=""> | Iodine (Colors A) | +0.03 ppm I |
| <img src="../../supplements/items/red-sea-iron-colors-c/thumb.webp" width="48" alt=""> | Iron (Colors C) | +0.02 ppm Fe |
| <img src="../../supplements/items/red-sea-potassium-colors-b/thumb.webp" width="48" alt=""> | Potassium (Colors B) | +1.75 ppm K |
| <img src="../../supplements/items/red-sea-reef-energy-plus/thumb.webp" width="48" alt=""> | Reef Energy Plus |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Reef Iodine |  |
|  | Reef Strontium |  |
|  | Reef Trace |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | A Element |  |
|  | K Element |  |
| <img src="../../supplements/items/tropic-marin-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.009 ppm K |

</details>

</details>

<details>
<summary><b>nutriënten</b> (13)</summary>

<details>
<summary>ESV (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Transition elements plus |  |

</details>

<details>
<summary>LCA (8)</summary>

|  | Supplement | 1 mL in 100 L |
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

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-no3po4-x/thumb.webp" width="48" alt=""> | NO3PO4-X |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Elimi-NP |  |
| <img src="../../supplements/items/tropic-marin-np-bacto-balance/thumb.webp" width="48" alt=""> | NP-Bacto-Balance |  |
|  | Plus-NP |  |

</details>

</details>

<details>
<summary><b>voer</b> (7)</summary>

<details>
<summary>Brightwell (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | KoralAmino |  |
|  | Restore |  |

</details>

<details>
<summary>Fauna Marine (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Amin |  |
|  | Min S |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-enhance/thumb.webp" width="48" alt=""> | Bio enhance |  |

</details>

<details>
<summary>Seachem (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Reef Plus |  |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-amino-organic/thumb.webp" width="48" alt=""> | Amino Organic |  |

</details>

</details>

<details>
<summary><b>pakket</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-program/thumb.webp" width="48" alt=""> | ReefCare |  |

</details>

</details>

<details>
<summary><b>pekel</b> (1)</summary>

<details>
<summary>DIY (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/diy-brine/thumb.webp" width="48" alt=""> | Brine | saliniteit (200 g/L) |

</details>

</details>

<details>
<summary><b>overige</b> (21)</summary>

<details>
<summary>LCA (11)</summary>

|  | Supplement | 1 mL in 100 L |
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

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-part-1-calcium-magnesium/thumb.webp" width="48" alt=""> | Part 1: Calcium & Magnesium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-2-kh-alkalinity-ph-stabilizer/thumb.webp" width="48" alt=""> | Part 2: KH/Alkalinity &PH stabilizer |  |
| <img src="../../supplements/items/red-sea-reefcare-part-3-iodine-potassium/thumb.webp" width="48" alt=""> | Part 3: Iodine & Potassium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-4-iron-bioactive-elements/thumb.webp" width="48" alt=""> | Part 4: Iron & Bioactive elements |  |

</details>

<details>
<summary>Triton (4)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
|  | Core7 elements 1 |  |
|  | Core7 elements 2 |  |
|  | Core7 elements 3A |  |
|  | Core7 elements 3B |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-all-for-reef/thumb.webp" width="48" alt=""> | All-For-Reef |  |
| <img src="../../supplements/items/tropic-marin-carbo-calcium/thumb.webp" width="48" alt=""> | Carbo Calcium |  |

</details>

</details>

</details>

<details>
<summary><b>Waterparameters</b> (20, per categorie)</summary>

<details>
<summary><b>fysisch</b> (5)</summary>

| Symbool | Parameter | Eenheid | Rifbereik |
|---|---|---|---|
| O2 | Dissolved oxygen | mg/L | 6-9 (7) |
| ORP | ORP | mV | 300-450 (380) |
| pH | pH | pH | 7.8-8.4 (8.2) |
| Sal | Salinity | ppt | 33-35 (35) |
| T | Temperature | °C | 24-27 (25.5) |

</details>

<details>
<summary><b>licht</b> (3)</summary>

| Symbool | Parameter | Eenheid | Rifbereik |
|---|---|---|---|
| CCT | Colour temperature | K |  |
| Lux | Illuminance | lx |  |
| PAR | PAR | µmol/s·m² |  |

</details>

<details>
<summary><b>alkaliniteit</b> (1)</summary>

| Symbool | Parameter | Eenheid | Rifbereik |
|---|---|---|---|
| KH | Alkalinity | dKH | 7-8.5 (8) |

</details>

<details>
<summary><b>hoofdelement</b> (2)</summary>

| Symbool | Parameter | Eenheid | Rifbereik |
|---|---|---|---|
| Ca | Calcium | ppm | 410-450 (430) |
| Mg | Magnesium | ppm | 1250-1400 (1340) |

</details>

<details>
<summary><b>nevenelement</b> (2)</summary>

| Symbool | Parameter | Eenheid | Rifbereik |
|---|---|---|---|
| K | Potassium | ppm | 380-420 (400) |
| Sr | Strontium | ppm | 8-10 (9) |

</details>

<details>
<summary><b>sporenelement</b> (2)</summary>

| Symbool | Parameter | Eenheid | Rifbereik |
|---|---|---|---|
| I | Iodine | ppb | 40-80 (60) |
| Fe | Iron | ppb | 5-20 (5) |

</details>

<details>
<summary><b>nutriënt</b> (5)</summary>

| Symbool | Parameter | Eenheid | Rifbereik |
|---|---|---|---|
| NH3 | Ammonia (free) | ppm | 0-0.02 (0) |
| NH4 | Ammonium | ppm | 0-0.1 (0) |
| NO3 | Nitrate | ppm | 1-10 (5) |
| NO2 | Nitrite | ppm | 0-0.05 (0) |
| PO4 | Phosphate | ppm | 0.02-0.1 (0.05) |

</details>

</details>

<details>
<summary><b>Watertests</b> (12, 3 merken, per parameter en merk)</summary>

<details>
<summary><b>KH</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Marine KH Test | KH (titratie) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Reef Foundation Pro Alkalinity Test | KH (titratie) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | KH/Alkalinity Profi Test | KH (titratie) |

</details>

</details>

<details>
<summary><b>Ca</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Marine Calcium Test | Ca (titratie) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Reef Foundation Pro Calcium Test | Ca (titratie) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Calcium Profi Test | Ca (titratie) |

</details>

</details>

<details>
<summary><b>Mg</b> (2)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Reef Foundation Pro Magnesium Test | Mg (titratie) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Mg Profi Test | Mg (titratie) |

</details>

</details>

<details>
<summary><b>K</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Kalium Potassium Test (colour 2) | K (titratie) |

</details>

</details>

<details>
<summary><b>NO3</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Nitrate Test Kit | NO3 (directe aflezing) |

</details>

</details>

<details>
<summary><b>I</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Marine Iodine Test | I (directe aflezing) |

</details>

</details>

<details>
<summary><b>no2</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameters |
|---|---|---|
|  | Nitrite Test Kit | no2 (directe aflezing) |

</details>

</details>

</details>

<!-- catalog:end -->

## Licentie

Catalogusgegevens en afbeeldingen: CC BY 4.0. Scripts: MIT. Zie [LICENSE.md](../../LICENSE.md).
