# reeftech-catalog
> <a href="https://elwinmage.github.io/elwintech/de/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Teil von [**ElwinTech**](https://elwinmage.github.io/elwintech/de/) — das ganze Haus in Home Assistant, mit seiner animierten 3D-Ansicht: Gebäude, Wasser, Aquarium, Wartung und Infrastruktur.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reeftech-catalog.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/reeftech-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/reeftech-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/blob/main/LICENSE.md)

**Verfügbare Sprachen:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

Datenkatalog des ReefTech-Ökosystems: nicht vernetzte Geräte mit ihren
Wartungsaufgaben, Dosier-Supplemente, Referenzparameter und Wassertests. Ein Heizungsmodell oder ein neues
Supplement hinzuzufügen ist ein Pull Request hier, kein neues Release der Integrationen oder
der Karten.

| Sektion | Inhalt | Heruntergeladen von | Angezeigt von |
|---|---|---|---|
| `equipment` | Aufgabenbibliothek, Gerätekategorien (generisches Bild und Aufgaben), Gerätemodelle | [reef_maintenance](https://github.com/Elwinmage/ha-reef-maintenance-component) (Bereich `aquarium`), [maintenance_hub](https://github.com/Elwinmage/ha-maintenance-hub) (alle Bereiche) | ha-reef-card (RSPower-Steckdosen, Wartungsansicht), Karte des Maintenance Hub |
| `supplements` | Supplemente, Flaschenbilder, Dosierdaten | [redsea](https://github.com/Elwinmage/ha-reefbeat-component) | ha-reef-card (ReefDose) |
| `parameters` | Wasserparameter: Einheit, Referenzbereich und, für jene, die ReefDose regeln kann, die `regulation`-Daten (Toleranz, größte Tageskorrektur, Schrittweite) | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component) | ha-reef-card (Riffparameter, ReefDose) |
| `water_tests` | Wassertest-Sets und elektronische Messgeräte, mit den Umrechnungstabellen ihrer Titrationen und den Farbfeldern ihrer Farbkarten | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component), [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter-firmware) | ha-reef-card (ReefDose) |

Die Karten greifen nie auf das Netzwerk zu: Die Integrationen laden die Releases herunter, prüfen
sie, legen sie unter `<config>` ab und liefern sie lokal aus, mit einem eingebauten
Snapshot für ihren ersten Start und für Offline-Installationen. Die Integrationsseite
wird einmal in [`client/`](../../client) geschrieben und von
`scripts/sync_client.py` in jede Integration kopiert. Siehe [doc/consumers.md](../../doc/consumers.md).

## Aufbau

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

Ein Datei- oder Ordnername ist die ID des Eintrags. IDs sind **stabil**: Die
Konfigurationen der Anwender verweisen darauf, ein Eintrag wird also nie umbenannt, nur entfernt.

## Parameter

Ein Parameter hat eine Anzeige-`unit`, einen Referenzbereich `range` (`min`, `low`, `optimal`,
`high`, `max`) und, wenn ReefDose ihn regeln kann, einen `regulation`-Block in dieser
Einheit: `tolerance` (Abstand zum Ziel, unter dem nichts korrigiert wird),
`max_rate` (größte Korrektur pro Tag) und `step`. Das Standardziel ist
`range.optimal`; ein Parameter ohne `regulation` wird nicht zur
Regelung angeboten. Spurenelemente stehen in ppb (Jod, Eisen).

## Wassertests

Ein Eintrag ist ein Produkt (ein Set, ein elektronisches Messgerät), das einen `parameter`
des Parameterkatalogs misst, in der Einheit dieses Parameters (ein einzelner Test, des Formats wegen in
der Liste `tests` gehalten). Ein Set, das mehrere Parameter testet, ergibt einen
Eintrag pro Parameter; zwei Bereiche desselben Parameters ergeben zwei Einträge.

- `method: direct`: Der Wert wird abgelesen (Messgerät, Farbkarte). Ein optionaler
  `range` gibt an, was der Test ablesen kann.
- `reaction_time_s` (optional): Sekunden Wartezeit zwischen dem letzten Reagenz
  und dem Ablesen, laut Anleitung des Kits. Farbleser nutzen sie für ihre
  Reaktionstimer.
- `method: titration`: Der Anwender zählt das verbrauchte Reagenz (`ml` oder `drops`), und
  die `table` des Herstellers (Punkte `amount -> value`) macht daraus einen Wert;
  zwischen zwei Punkten wird linear interpoliert, außerhalb der Tabelle
  wird nichts extrapoliert. Der ablesbare Bereich ergibt sich aus der Tabelle.
- Die Tabellen stammen aus den Anleitungen der Hersteller; `verified: true` verlangt eine `source`.
  Ein ungeprüfter Test kann verwendet werden: Die Karte zeigt einen Hinweis, dass seine Tabelle nicht
  geprüft wurde.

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

`client/catalog_conversion.py` übernimmt die Umrechnung für die Konsumenten.

## Geräte

- **Bereiche** (`aquarium`, `pool`, `home`) sagen, wo ein Gerät zu Hause ist.
  reef_maintenance behält die `aquarium`-Einträge, maintenance_hub behält alle.
- Eine **Kategorie** funktioniert für sich allein: Ein Gerät, das mit „Heizung“ verknüpft ist, erhält bereits
  ein Bild und die üblichen Heizungsaufgaben. Ein **Modell** verfeinert sie nur (eigenes Bild,
  Nennleistung, andere Intervalle).
- **Aufgaben** sind gemeinsame Vorlagen (`equipment/tasks/`) mit Namen und
  Beschreibungen in jeder Sprache. Kategorien und Modelle verweisen darauf und können
  `schedule` und `regulatory` überschreiben. Ein Modell behält die Aufgaben seiner Kategorie, sofern
  `inherit_maintenance` nicht `false` ist.
- **Intervalle** sind entweder `interval` (Einheit `days`/`weeks`/`months`/`years`,
  mit einem Standardwert und den Grenzen, innerhalb derer der Anwender wählen kann) oder `seasonal`
  (jährliches Ankerdatum, Aufgabe `window_days` davor fällig).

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

## Supplemente

Die 95 Supplemente von ha-reef-card (12 Marken, mit ihren Flaschenbildern) liegen
hier; die Karte bringt sie nicht mehr selbst mit.

- `uid`: UID der Red-Sea-Cloud (Karte und redsea finden die Supplemente darüber);
  `fullname`: `<Marke> - <Name>`, wie die ReefBeat-Bibliothek ihn kennt. Beide sind
  eindeutig und ändern sich nie.
- `name` ist der Produktname wie aufgedruckt (nicht übersetzt); `display_name` und
  `short_name` sind die Beschriftungen des Dosierkopfs und des Flaschenbilds.
- `sizes`: Flaschengrößen in mL, die für das Behältervolumen angeboten werden.
- `kind`: `kh`, `ca`, `mg`, `trace`, `nutrient`, `food`, `bundle`, `brine`,
  `other`.
- `bundle` (nur Art `bundle`): seine Teile, jedes ein weiteres Supplement des
  Katalogs, mit einem Platz und einem Dosierverhältnis zu Teil 1 (Red Sea ReefCare).
- `effects`: Anstieg eines Parameters für **1 mL in 100 L**, verwendet vom automatischen
  Dosiervorschlag. Werte außerhalb plausibler Grenzen werden von den Prüfungen abgelehnt.
- `verified`: Dosierdaten mit dem Hersteller abgeglichen, mit einer `source`.
  Ungeprüfte Wirkungen werden nie für automatische Vorschläge verwendet.
- `brine` (selbst angesetzte Sole) ist die einzige Art mit `concentration_g_l` und die einzige,
  die die Salinitätsregelung steuern darf (`"regulation": ["salinity"]`); ihr
  Anstieg wird aus der Konzentration berechnet, sie hat daher keine `effects`.

## Releases

*Actions → Release* veröffentlicht eine Sektion oder beide (`all`, der Standard), mit
einer Version wie `2026.11.0`. Jede Sektion behält ihre eigenen Releases; mit `all` wird eine
Sektion ohne Änderung seit ihrem vorigen Release übersprungen.
`min_integration` nimmt eine Liste für beide Sektionen (`redsea=2.1.0
reef_maintenance=0.3.0`), wobei jede Sektion ihre eigenen Konsumenten behält.

- `<section>-<version>`: die Archive der geänderten Einträge, das Manifest
  und die Notizen. Unveränderte Einträge verweisen weiter auf das Release, das sie gebaut hat,
  sodass die Integrationen nur herunterladen, was sich geändert hat. **Löschen Sie nie ein versioniertes
  Release.**
- `<section>-latest`: nur die aktuelle `manifest.json`, unter einer festen URL.

Jedes Release enthält außerdem `schema.zip`: die JSON-Schemas der Sektion (nur
Daten, nie Code), referenziert vom Eintrag `schema` des Manifests. Werkzeuge, die
den Katalog bearbeiten, prüfen ihre Entwürfe gegen die Schemas des Releases, das die
Integrationen installiert haben; die Integrationen, die die Einträge lesen, ignorieren es.

Führen Sie nach einem Release `sync_client.py` aus, damit die nächste Version jeder
Integration einen aktuellen eingebauten Snapshot mitbringt.

Das Manifest nennt je Eintrag dessen Art, Bereiche, Archiv, sha256, Größe und die
Version, die ihn zuletzt geändert hat, sowie die älteste Version jeder Integration, die
die Sektion lesen kann (`min_integration`).

## Prüfungen

```
pip install -r requirements.txt
pre-commit install                  # same checks as the CI, before each commit
python scripts/validate.py          # errors fail, warnings are listed
python scripts/validate.py --strict # warnings fail too
python scripts/readme_catalog.py    # refresh the lists of the READMEs (the CI does it after a merge)
pytest --cov=scripts --cov=client
python scripts/sync_client.py --base .. [--check]  # refresh the integrations' copies
```

Warnungen betreffen fehlende Übersetzungen von Aufgaben und Geräten (`en` ist
Pflicht, `fr de es it pl pt` werden erwartet), fehlende Bilder und ungeprüfte
Dosierdaten. Siehe
[CONTRIBUTING.md](../../CONTRIBUTING.md), um einen Eintrag hinzuzufügen.

## Kataloginhalt

Die folgenden Listen schreibt `scripts/readme_catalog.py` aus dem Katalog
selbst. Der Workflow *README lists* aktualisiert sie nach jedem Merge auf `main`,
ein Pull Request fügt also nur den Ordner seines Eintrags hinzu.

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Gerätekategorien</b> (43)</summary>

|  | ID | Kategorie | Bereiche | Standardaufgaben |
|---|---|---|---|---|
|  | `air_conditioner` | Air conditioner | home | Clean indoor unit filters, Clean and disinfect indoor coils, Clean the outdoor unit, Check condensate drain, Replace remote control batteries, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
|  | `aquarium` | Aquarium (routine) | aquarium | Wasserwechsel, Scheiben reinigen, ICP / Wasseranalyse im Labor, RO/DI-Filter ersetzen, Technikbecken reinigen, Sandbett absaugen |
|  | `ato_pump` | Top-off pump | aquarium | Level sensor cleaning, Pump cleaning |
|  | `boiler` | Boiler | home | Boiler servicing, Chimney sweeping, Check heating circuit pressure, Check expansion vessel |
|  | `chiller` | Chiller | aquarium | Condenser cleaning |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | `circulation_pump` | Circulation pump | aquarium | Pump cleaning, Magnethalter und Befestigung reinigen, Pumpe entkalken, Verschleißteile-Set ersetzen |
|  | `co_detector` | Carbon monoxide detector | home | Test CO detector |
|  | `dishwasher` | Dishwasher | home | Dishwasher: clean the filter |
|  | `dryer` | Tumble dryer | home | Dryer: clean the condenser |
|  | `electrical_panel` | Electrical panel | home | Test residual-current device |
|  | `fan` | Cooling fan | aquarium | Fan cleaning |
|  | `fireplace` | Fireplace or stove | home | Chimney sweeping |
|  | `fridge` | Fridge | home | Fridge: defrost and clean rear grille, Fridge: replace water filter |
|  | `heat_pump` | Heat pump | home | Evaporator cleaning, Heat pump: clean the outdoor unit, Heat pump: clean the water circuit filter, Check heating circuit pressure, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
| <img src="../../equipment/categories/heater/thumb.webp" width="48" alt=""> | `heater` | Heizung | aquarium | Visual inspection, Heater test, Heater cleaning |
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
|  | `return_pump` | Return pump | aquarium | Ansaugkorb reinigen, Pump cleaning, Pumpe entkalken, Verschleißteile-Set ersetzen |
|  | `robot_mower` | Robot mower | home | Robot mower: replace blades, Robot mower: winterize |
| <img src="../../equipment/categories/skimmer/thumb.webp" width="48" alt=""> | `skimmer` | Protein skimmer | aquarium | Schaumtopf reinigen, Venturi und Luftschlauch reinigen, Nadelrad reinigen, Abschäumerkörper entkalken, Verschleißteile-Set ersetzen |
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
<summary><b>Gerätemodelle</b> (7, nach Kategorie und Marke)</summary>

<details>
<summary><b>Circulation pump</b> (4)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modell | Leistung | Aufgaben |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | SLW / MLW / SCP / SOW |  | Pump cleaning, Magnethalter und Befestigung reinigen, Pumpe entkalken, Verschleißteile-Set ersetzen |

</details>

<details>
<summary>Tunze (3)</summary>

|  | Modell | Leistung | Aufgaben |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Silence / Silence PRO |  | Ansaugkorb reinigen, Pump cleaning, Pumpe entkalken, Verschleißteile-Set ersetzen |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle nanostream |  | Pump cleaning, Magnethalter und Befestigung reinigen, Pumpe entkalken, Verschleißteile-Set ersetzen |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle stream / stream 3 |  | Pump cleaning, Magnethalter und Befestigung reinigen, Pumpe entkalken, Verschleißteile-Set ersetzen |

</details>

</details>

<details>
<summary><b>Heizung</b> (2)</summary>

<details>
<summary>Eheim (2)</summary>

|  | Modell | Leistung | Aufgaben |
|---|---|---|---|
| <img src="../../equipment/items/eheim-thermocontrol-200/thumb.webp" width="48" alt=""> | thermocontrol 200 | 200 W | Visual inspection, Heater test, Heater cleaning |
| <img src="../../equipment/items/eheim-thermocontrol-300/thumb.webp" width="48" alt=""> | thermocontrol 300 | 300 W | Visual inspection, Heater test, Heater cleaning |

</details>

</details>

<details>
<summary><b>Return pump</b> (1)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modell | Leistung | Aufgaben |
|---|---|---|---|
|  | DCP / MDP |  | Ansaugkorb reinigen, Pump cleaning, Pumpe entkalken, Verschleißteile-Set ersetzen |

</details>

</details>

</details>

<details>
<summary><b>Wartungsaufgaben</b> (106)</summary>

| ID | Aufgabe | Intervall | Icon |
|---|---|---|---|
| `ac_condensate_check` | Check condensate drain | 6 Monate (3-12) | mdi:water-outline |
| `ac_exchanger_clean` | Clean and disinfect indoor coils | jährlich, 01/05 (-30 T) | mdi:spray |
| `ac_filters_clean` | Clean indoor unit filters | 1 Monat (1-4) | mdi:air-filter |
| `ac_outdoor_clean` | Clean the outdoor unit | 6 Monate (3-12) | mdi:hvac |
| `ac_remote_batteries` | Replace remote control batteries | 2 Jahre (1-4) | mdi:battery |
| `ato_sensor_clean` | Level sensor cleaning | 1 Monat (1-3) | mdi:water-plus |
| `boiler_service` | Boiler servicing | 1 Jahr | mdi:water-boiler |
| `carbon_replace` | Aktivkohle ersetzen | 4 Wochen (2-9) | mdi:grain |
| `chiller_condenser_clean` | Condenser cleaning | 6 Monate (3-12) | mdi:snowflake |
| `chimney_sweep` | Chimney sweeping | 1 Jahr | mdi:fireplace |
| `co_detector_test` | Test CO detector | 1 Monat (1-4) | mdi:molecule-co |
| `dishwasher_filter` | Dishwasher: clean the filter | 1 Monat (1-4) | mdi:dishwasher |
| `dryer_condenser` | Dryer: clean the condenser | 1 Monat (1-4) | mdi:tumble-dryer |
| `dusting` | Dusting and salt removal | 3 Monate (2-4) | mdi:broom |
| `expansion_vessel_check` | Check expansion vessel | 1 Jahr (1-2) | mdi:gauge-low |
| `fan_clean` | Fan cleaning | 3 Monate (1-6) | mdi:fan |
| `fridge_defrost` | Fridge: defrost and clean rear grille | 1 Jahr (1-2) | mdi:fridge-outline |
| `fridge_water_filter` | Fridge: replace water filter | 6 Monate (3-12) | mdi:fridge |
| `glass_clean` | Scheiben reinigen | 7 Tage (3-21) | mdi:square-opacity |
| `gutters_clean` | Clean gutters | jährlich, 15/11 (-30 T) | mdi:home-roof |
| `heat_pump_evaporator_clean` | Evaporator cleaning | 12 Monate (6-12) | mdi:heat-pump |
| `heater_clean` | Heater cleaning | 3 Monate (1-6) | mdi:spray-bottle |
| `heater_test` | Heater test | 1 Monat (1-3) | mdi:thermometer-check |
| `heating_power_flush` | Power flush the heating circuit | 5 Jahre (2-10) | mdi:water-sync |
| `heating_pressure_check` | Check heating circuit pressure | 1 Monat (1-4) | mdi:gauge |
| `heating_sludge_filter_clean` | Clean sludge / magnetic filter | jährlich, 01/09 (-30 T) | mdi:magnet |
| `hood_carbon_filter` | Range hood: replace carbon filter | 6 Monate (3-12) | mdi:grain |
| `hood_grease_filter` | Range hood: clean grease filter | 1 Monat (1-4) | mdi:stove |
| `hp_circuit_filter_clean` | Heat pump: clean the water circuit filter | 1 Jahr (1-2) | mdi:filter |
| `hp_outdoor_clean` | Heat pump: clean the outdoor unit | 6 Monate (3-12) | mdi:heat-pump-outline |
| `hvac_leak_check` | Refrigerant leak check | 1 Jahr (1-2) | mdi:gauge |
| `hvac_pro_service` | Professional service (heat pump / AC 4–70 kW) | 2 Jahre (1-4) | mdi:account-hard-hat |
| `icp_test` | ICP / Wasseranalyse im Labor | 3 Monate (1-6) | mdi:flask-outline |
| `irrigation_controller_batteries` | Irrigation: replace controller batteries | jährlich, 01/04 (-30 T) | mdi:battery |
| `irrigation_prefilter` | Irrigation: clean the pre-filter | 1 Monat (1-4) | mdi:sprinkler |
| `irrigation_restart` | Irrigation: restart | jährlich, 01/04 (-30 T) | mdi:sprinkler-variant |
| `irrigation_winterize` | Irrigation: purge before frost | jährlich, 01/11 (-30 T) | mdi:snowflake |
| `magnet_holder_clean` | Magnethalter und Befestigung reinigen | 6 Wochen (4-17) | mdi:magnet |
| `mower_blades` | Robot mower: replace blades | 2 Monate (1-4) | mdi:robot-mower |
| `mower_winterize` | Robot mower: winterize | jährlich, 15/11 (-30 T) | mdi:robot-mower-outline |
| `needle_wheel_clean` | Nadelrad reinigen | 2 Monate (1-4) | mdi:fan |
| `pellet_stove_clean` | Pellet stove: empty ash pan, clean burn pot | 1 Woche (1-4) | mdi:fireplace |
| `pool_cartridge_clean` | Clean filter cartridge | 2 Wochen (1-4) | mdi:filter |
| `pool_cover_clean` | Clean pool cover | jährlich, 01/04 (-30 T) | mdi:window-shutter |
| `pool_dosing_strainer_replace` | Replace dosing pump strainer | 1 Jahr (1-2) | mdi:filter-outline |
| `pool_dosing_tube_replace` | Replace peristaltic tube | 1 Jahr (1-2) | mdi:pipe |
| `pool_ec_calibrate` | Calibrate EC probe | 3 Monate (1-6) | mdi:tune-variant |
| `pool_ec_clean` | Clean EC probe | 1 Monat (1-4) | mdi:test-tube-empty |
| `pool_filter_backwash` | Filter backwash | 2 Wochen (1-4) | mdi:filter |
| `pool_glass_replace` | Replace filter glass media | 10 Jahre (5-20) | mdi:grain |
| `pool_hp_condensate_check` | Check condensate drain | jährlich, 01/04 (-30 T) | mdi:water-outline |
| `pool_hp_cover` | Fit the winter cover | jährlich, 15/10 (-30 T) | mdi:umbrella-outline |
| `pool_hp_drain` | Drain the heat exchanger before winter | jährlich, 15/10 (-30 T) | mdi:water-off |
| `pool_hp_fittings_check` | Check fittings, leaks and flow switch | jährlich, 01/04 (-30 T) | mdi:pipe-leak |
| `pool_hp_flow_check` | Check flow rate and bypass setting | jährlich, 01/04 (-30 T) | mdi:valve |
| `pool_hp_pro_check` | Professional check (refrigerant, electrical) | 2 Jahre (1-4) | mdi:account-hard-hat |
| `pool_orp_calibrate` | Calibrate ORP probe | 3 Monate (1-6) | mdi:tune-variant |
| `pool_orp_clean` | Clean ORP probe | 1 Monat (1-4) | mdi:test-tube-empty |
| `pool_ph_calibrate` | Calibrate pH probe | 3 Monate (1-6) | mdi:tune-variant |
| `pool_ph_clean` | Clean pH probe | 1 Monat (1-4) | mdi:test-tube-empty |
| `pool_prefilter_clean` | Pre-filter basket | 1 Woche (1-4) | mdi:filter |
| `pool_prefilter_seal_check` | Check pre-filter lid and seal | 6 Monate (3-12) | mdi:circle-outline |
| `pool_restart` | Pool restart | jährlich, 15/04 (-30 T) | mdi:pool |
| `pool_robot_brushes_check` | Robot: check brushes and tracks | 6 Monate (3-12) | mdi:brush |
| `pool_robot_filter_clean` | Robot: clean the filter | 1 Woche (1-4) | mdi:robot-vacuum |
| `pool_salt_cell_descale` | Descale salt chlorinator cell | 3 Monate (1-6) | mdi:spray-bottle |
| `pool_salt_cell_replace` | Replace salt chlorinator cell | 5 Jahre (2-10) | mdi:battery-sync |
| `pool_sand_replace` | Replace filter sand | 5 Jahre (2-10) | mdi:grain |
| `pool_skimmer_baskets` | Empty skimmer baskets | 1 Woche (1-4) | mdi:basket-outline |
| `pool_water_analysis` | Full water analysis (TA, TH, stabilizer) | 1 Monat (1-4) | mdi:test-tube |
| `pool_waterline_clean` | Clean the waterline | 2 Wochen (1-4) | mdi:waves |
| `pool_winterize` | Pool winterizing | jährlich, 15/10 (-30 T) | mdi:snowflake |
| `probe_calibrate` | Sonde kalibrieren | 3 Monate (1-6) | mdi:tune-variant |
| `probe_clean` | Sonde reinigen | 2 Monate (1-4) | mdi:test-tube |
| `pump_clean` | Pump cleaning | 3 Monate (1-6) | mdi:pump |
| `pump_descale` | Pumpe entkalken | 6 Monate (3-12) | mdi:spray-bottle |
| `radiators_bleed` | Bleed radiators | jährlich, 01/10 (-30 T) | mdi:radiator |
| `rcd_test` | Test residual-current device | 6 Monate (3-12) | mdi:flash-alert |
| `reactor_media_replace` | Reactor media replacement | 3 Monate (1-6) | mdi:flask |
| `resin_replace` | Harze ersetzen | 2 Monate (1-4) | mdi:dots-hexagon |
| `rodi_filter_replace` | RO/DI-Filter ersetzen | 6 Monate (3-12) | mdi:water-opacity |
| `sand_vacuum` | Sandbett absaugen | 4 Wochen (2-8) | mdi:vacuum |
| `skimmer_body_descale` | Abschäumerkörper entkalken | 6 Monate (3-12) | mdi:spray-bottle |
| `skimmer_clean` | Skimmer cleaning | 1 Woche (1-4) | mdi:flask-empty-outline |
| `skimmer_cup_clean` | Schaumtopf reinigen | 2 Wochen (1-4) | mdi:cup-water |
| `smoke_detector_battery` | Replace smoke detector batteries | 1 Jahr (1-2) | mdi:battery-alert |
| `smoke_detector_replace` | Replace smoke detector | 10 Jahre (5-20) | mdi:smoke-detector-variant |
| `smoke_detector_test` | Test smoke detectors | 1 Monat (1-4) | mdi:smoke-detector |
| `sock_replace` | Filtersocke wechseln | 7 Tage (3-21) | mdi:sack |
| `softener_salt_refill` | Softener salt | 4 Wochen (1-8) | mdi:shaker-outline |
| `softener_service` | Softener servicing | 1 Jahr (1-2) | mdi:wrench |
| `strainer_clean` | Ansaugkorb reinigen | 6 Wochen (3-9) | mdi:filter-variant |
| `sump_clean` | Technikbecken reinigen | 3 Monate (1-6) | mdi:waves-arrow-right |
| `thermostat_batteries` | Replace thermostat and radiator valve batteries | jährlich, 01/09 (-30 T) | mdi:battery-sync |
| `uv_lamp_replace` | UV lamp replacement | 12 Monate (6-12) | mdi:lightbulb-on |
| `uv_quartz_clean` | Quartz sleeve cleaning | 6 Monate (3-12) | mdi:spray-bottle |
| `venturi_clean` | Venturi und Luftschlauch reinigen | 4 Wochen (2-8) | mdi:weather-windy |
| `visual_inspection` | Visual inspection | 1 Monat (1-3) | mdi:eye |
| `vmc_filter_replace` | Ventilation filters | 6 Monate (3-12) | mdi:air-filter |
| `vmc_vent_clean` | Air vents cleaning | 12 Monate (6-12) | mdi:hvac |
| `washer_maintenance` | Washing machine: clean drain filter, run a maintenance cycle | 3 Monate (1-6) | mdi:washing-machine |
| `water_change` | Wasserwechsel | 2 Wochen (1-52) | mdi:water-sync |
| `water_filter_cartridge` | Replace water inlet filter cartridge | 6 Monate (3-12) | mdi:water-opacity |
| `water_heater_descale` | Water heater: descale and check anode | 2 Jahre (1-4) | mdi:water-boiler-alert |
| `water_heater_safety_valve` | Water heater: operate the safety group | 1 Monat (1-4) | mdi:water-boiler |
| `wear_parts_replace` | Verschleißteile-Set ersetzen | 24 Monate (12-36) | mdi:cog-refresh |

</details>

<details>
<summary><b>Supplemente</b> (120, 13 Marken, nach Art und Marke)</summary>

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
<summary><b>Spurenelemente</b> (32)</summary>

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
<summary><b>Nährstoffe</b> (13)</summary>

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
<summary><b>Futter</b> (7)</summary>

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
<summary><b>Set</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-program/thumb.webp" width="48" alt=""> | ReefCare |  |

</details>

</details>

<details>
<summary><b>Sole</b> (1)</summary>

<details>
<summary>DIY (1)</summary>

|  | Supplement | 1 mL in 100 L |
|---|---|---|
| <img src="../../supplements/items/diy-brine/thumb.webp" width="48" alt=""> | Brine | Salinität (200 g/L) |

</details>

</details>

<details>
<summary><b>Sonstiges</b> (21)</summary>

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
<summary><b>Wasserparameter</b> (20, nach Kategorie)</summary>

<details>
<summary><b>physikalisch</b> (5)</summary>

| Symbol | Parameter | Einheit | Riffbereich |
|---|---|---|---|
| O2 | Dissolved oxygen | mg/L | 6-9 (7) |
| ORP | ORP | mV | 300-450 (380) |
| pH | pH | pH | 7.8-8.4 (8.2) |
| Sal | Salinity | ppt | 33-35 (35) |
| T | Temperature | °C | 24-27 (25.5) |

</details>

<details>
<summary><b>Licht</b> (3)</summary>

| Symbol | Parameter | Einheit | Riffbereich |
|---|---|---|---|
| CCT | Colour temperature | K |  |
| Lux | Illuminance | lx |  |
| PAR | PAR | µmol/s·m² |  |

</details>

<details>
<summary><b>Alkalinität</b> (1)</summary>

| Symbol | Parameter | Einheit | Riffbereich |
|---|---|---|---|
| KH | Alkalinity | dKH | 7-8.5 (8) |

</details>

<details>
<summary><b>Hauptelement</b> (2)</summary>

| Symbol | Parameter | Einheit | Riffbereich |
|---|---|---|---|
| Ca | Calcium | ppm | 410-450 (430) |
| Mg | Magnesium | ppm | 1250-1400 (1340) |

</details>

<details>
<summary><b>Nebenelement</b> (2)</summary>

| Symbol | Parameter | Einheit | Riffbereich |
|---|---|---|---|
| K | Potassium | ppm | 380-420 (400) |
| Sr | Strontium | ppm | 8-10 (9) |

</details>

<details>
<summary><b>Spurenelement</b> (2)</summary>

| Symbol | Parameter | Einheit | Riffbereich |
|---|---|---|---|
| I | Iodine | ppb | 40-80 (60) |
| Fe | Iron | ppb | 5-20 (5) |

</details>

<details>
<summary><b>Nährstoff</b> (5)</summary>

| Symbol | Parameter | Einheit | Riffbereich |
|---|---|---|---|
| NH3 | Ammonia (free) | ppm | 0-0.02 (0) |
| NH4 | Ammonium | ppm | 0-0.1 (0) |
| NO3 | Nitrate | ppm | 1-10 (5) |
| NO2 | Nitrite | ppm | 0-0.05 (0) |
| PO4 | Phosphate | ppm | 0.02-0.1 (0.05) |

</details>

</details>

<details>
<summary><b>Wassertests</b> (12, 3 Marken, nach Parameter und Marke)</summary>

<details>
<summary><b>KH</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Marine KH Test | KH (Titration) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Reef Foundation Pro Alkalinity Test | KH (Titration) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | KH/Alkalinity Profi Test | KH (Titration) |

</details>

</details>

<details>
<summary><b>Ca</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Marine Calcium Test | Ca (Titration) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Reef Foundation Pro Calcium Test | Ca (Titration) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Calcium Profi Test | Ca (Titration) |

</details>

</details>

<details>
<summary><b>Mg</b> (2)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Reef Foundation Pro Magnesium Test | Mg (Titration) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Mg Profi Test | Mg (Titration) |

</details>

</details>

<details>
<summary><b>K</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Kalium Potassium Test (colour 2) | K (Titration) |

</details>

</details>

<details>
<summary><b>NO3</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Nitrate Test Kit | NO3 (Direktablesung) |

</details>

</details>

<details>
<summary><b>I</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Marine Iodine Test | I (Direktablesung) |

</details>

</details>

<details>
<summary><b>no2</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parameter |
|---|---|---|
|  | Nitrite Test Kit | no2 (Direktablesung) |

</details>

</details>

</details>

<!-- catalog:end -->

## Lizenz

Katalogdaten und Bilder: CC BY 4.0. Skripte: MIT. Siehe [LICENSE.md](../../LICENSE.md).
