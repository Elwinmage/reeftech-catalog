# reeftech-catalog
> <a href="https://elwinmage.github.io/elwintech/es/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Forma parte de [**ElwinTech**](https://elwinmage.github.io/elwintech/es/) — toda la casa en Home Assistant, con su vista 3D animada: edificio, agua, acuario, mantenimiento e infraestructura.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reeftech-catalog.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/reeftech-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/reeftech-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/blob/main/LICENSE.md)

**Idiomas disponibles:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](../pt/README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

Catálogo de datos del ecosistema ReefTech: equipos no conectados con sus
tareas de mantenimiento, suplementos de dosificación, parámetros de referencia y tests de agua. Añadir un modelo de calentador o un nuevo
suplemento es una pull request aquí, no una nueva versión de las integraciones ni de
las tarjetas.

| Sección | Contenido | Descargada por | Mostrada por |
|---|---|---|---|
| `equipment` | biblioteca de tareas, categorías de equipos (imagen genérica y tareas), modelos de equipos | [reef_maintenance](https://github.com/Elwinmage/ha-reef-maintenance-component) (ámbito `aquarium`), [maintenance_hub](https://github.com/Elwinmage/ha-maintenance-hub) (todos los ámbitos) | ha-reef-card (tomas RSPower, vista de mantenimiento), tarjeta del maintenance hub |
| `supplements` | suplementos, imágenes de los envases, datos de dosificación | [redsea](https://github.com/Elwinmage/ha-reefbeat-component) | ha-reef-card (ReefDose) |
| `parameters` | parámetros del agua: unidad, rango de referencia y, para los que ReefDose puede regular, los datos `regulation` (tolerancia, mayor corrección diaria, paso) | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component) | ha-reef-card (parámetros del arrecife, ReefDose) |
| `water_tests` | kits de test de agua y medidores electrónicos, con las tablas de conversión de sus valoraciones y los colores de sus cartas de colores | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component), [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter-firmware) | ha-reef-card (ReefDose) |

Las tarjetas nunca acceden a la red: las integraciones descargan las versiones, las
comprueban, las guardan en `<config>` y las sirven en local, con una
instantánea integrada para su primer arranque y para las instalaciones sin conexión. La parte de la integración
se escribe una sola vez en [`client/`](../../client) y `scripts/sync_client.py` la copia en cada
integración. Véase [doc/consumers.md](../../doc/consumers.md).

## Estructura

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

El nombre de un archivo o de una carpeta es el identificador de la entrada. Los identificadores son **estables**: las
configuraciones de los usuarios hacen referencia a ellos, así que una entrada nunca se renombra, solo se elimina.

## Parámetros

Un parámetro tiene una `unit` de presentación, un rango de referencia `range` (`min`, `low`, `optimal`,
`high`, `max`) y, cuando ReefDose puede regularlo, un bloque `regulation` en esa
unidad: `tolerance` (diferencia respecto al objetivo por debajo de la cual no se corrige nada),
`max_rate` (mayor corrección por día) y `step`. El objetivo por defecto es
`range.optimal`; un parámetro sin `regulation` no se ofrece para la
regulación. Los oligoelementos van en ppb (yodo, hierro).

## Tests de agua

Una entrada es un producto (un kit, un medidor electrónico) que mide un `parameter`
del catálogo de parámetros, en la unidad de ese parámetro (un único test, guardado en
la lista `tests` por el formato). Un kit que analiza varios parámetros es una
entrada por parámetro; dos rangos del mismo parámetro son dos entradas.

- `method: direct`: el valor se lee (medidor, carta de colores). Un `range`
  opcional indica lo que el test puede leer.
- `reaction_time_s` (opcional): segundos de espera entre el último reactivo y
  la lectura, según las instrucciones del kit. Los lectores de color lo usan
  para sus temporizadores de reacción.
- `method: titration`: el usuario cuenta el reactivo empleado (`ml` o `drops`) y
  la `table` del fabricante (puntos `amount -> value`) lo convierte en un valor;
  entre dos puntos el valor se interpola linealmente, fuera de la tabla
  no se extrapola nada. El rango legible sale de la tabla.
- Las tablas proceden de los manuales de los fabricantes; `verified: true` exige una `source`.
  Un test sin verificar se puede usar: la tarjeta muestra un aviso de que su tabla no
  se ha comprobado.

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

`client/catalog_conversion.py` hace la conversión para los consumidores.

## Equipos

- Los **ámbitos** (`aquarium`, `pool`, `home`) indican dónde vive un equipo.
  reef_maintenance conserva las entradas `aquarium`, maintenance_hub las conserva todas.
- Una **categoría** funciona por sí sola: un equipo vinculado a «calentador» ya recibe
  una imagen y las tareas habituales de un calentador. Un **modelo** solo la afina (imagen propia,
  potencia nominal, otros intervalos).
- Las **tareas** son plantillas compartidas (`equipment/tasks/`) que llevan los nombres y las
  descripciones en todos los idiomas. Las categorías y los modelos hacen referencia a ellas y pueden
  redefinir `schedule` y `regulatory`. Un modelo conserva las tareas de su categoría salvo que
  `inherit_maintenance` sea `false`.
- Las **periodicidades** son `interval` (unidad `days`/`weeks`/`months`/`years`,
  con un valor por defecto y los límites dentro de los que puede elegir el usuario) o `seasonal`
  (fecha de anclaje anual, tarea pendiente `window_days` antes de ella).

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

## Suplementos

Los 95 suplementos de ha-reef-card (12 marcas, con las imágenes de sus envases) viven
aquí; la tarjeta ya no los incorpora.

- `uid`: uid de la nube de Red Sea (la tarjeta y redsea buscan los suplementos por él);
  `fullname`: `<marca> - <nombre>` tal como lo conoce la biblioteca ReefBeat. Ambos son
  únicos y no cambian nunca.
- `name` es el nombre del producto tal como está impreso (sin traducir); `display_name` y
  `short_name` son las etiquetas del cabezal de dosificación y de la imagen del envase.
- `sizes`: tamaños de envase en mL que se ofrecen para el volumen del recipiente.
- `kind`: `kh`, `ca`, `mg`, `trace`, `nutrient`, `food`, `bundle`, `brine`,
  `other`.
- `bundle` (solo el tipo `bundle`): sus partes, cada una otro suplemento del
  catálogo, con una ranura y una proporción de dosificación respecto a la parte 1 (Red Sea ReefCare).
- `effects`: subida de un parámetro para **1 mL en 100 L**, usada por la propuesta
  automática de dosis. Los valores fuera de límites plausibles los rechazan las comprobaciones.
- `verified`: datos de dosificación contrastados con el fabricante, con una `source`.
  Los efectos sin verificar nunca se usan para las propuestas automáticas.
- `brine` (salmuera casera) es el único tipo con `concentration_g_l` y el único
  autorizado a gobernar la regulación de la salinidad (`"regulation": ["salinity"]`); su
  subida se calcula a partir de la concentración, así que no tiene `effects`.

## Versiones

*Actions → Release* publica una sección o las dos (`all`, por defecto), con
una versión como `2026.11.0`. Cada sección mantiene sus propias versiones; con `all`, una
sección sin cambios desde su versión anterior se omite.
`min_integration` recibe una única lista para las dos secciones (`redsea=2.1.0
reef_maintenance=0.3.0`), y cada sección conserva sus propios consumidores.

- `<section>-<version>`: los archivos de las entradas que han cambiado, el manifiesto
  y las notas. Las entradas sin cambios siguen apuntando a la versión que las construyó,
  de modo que las integraciones solo descargan lo que ha cambiado. **No elimine nunca una versión
  numerada.**
- `<section>-latest`: solo el `manifest.json` actual, en una URL fija.

Cada versión incluye además `schema.zip`: los esquemas JSON de la sección (solo
datos, nunca código), referenciados por el registro `schema` del manifiesto. Las herramientas que
editan el catálogo comprueban sus borradores con los esquemas de la versión que tienen instalada
las integraciones; las integraciones que leen las entradas lo ignoran.

Después de una versión, ejecute `sync_client.py` para que la siguiente versión de cada
integración incluya una instantánea integrada actualizada.

El manifiesto indica, para cada entrada, su tipo, sus ámbitos, su archivo, su sha256, su tamaño y la
versión que la modificó por última vez, además de la versión más antigua de cada integración capaz
de leer la sección (`min_integration`).

## Comprobaciones

```
pip install -r requirements.txt
pre-commit install                  # same checks as the CI, before each commit
python scripts/validate.py          # errors fail, warnings are listed
python scripts/validate.py --strict # warnings fail too
python scripts/readme_catalog.py    # refresh the lists of the READMEs (the CI does it after a merge)
pytest --cov=scripts --cov=client
python scripts/sync_client.py --base .. [--check]  # refresh the integrations' copies
```

Los avisos señalan las traducciones que faltan de tareas y equipos (`en` es
obligatorio, `fr de es it pl pt` esperados), las imágenes que faltan y los datos de dosificación
sin verificar. Véase
[CONTRIBUTING.md](../../CONTRIBUTING.md) para añadir una entrada.

## Contenido del catálogo

Las listas siguientes las escribe `scripts/readme_catalog.py` a partir del propio
catálogo. El workflow *README lists* las actualiza tras cada fusión en `main`,
de modo que una pull request solo añade la carpeta de su entrada.

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Categorías de equipos</b> (43)</summary>

|  | Id | Categoría | Ámbitos | Tareas por defecto |
|---|---|---|---|---|
|  | `air_conditioner` | Air conditioner | home | Clean indoor unit filters, Clean and disinfect indoor coils, Clean the outdoor unit, Check condensate drain, Replace remote control batteries, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
|  | `aquarium` | Aquarium (routine) | aquarium | Cambio de agua, Limpiar los cristales, Análisis ICP / test de agua en laboratorio, Sustituir los filtros RO/DI, Limpiar el sump, Sifonar el lecho de arena |
|  | `ato_pump` | Top-off pump | aquarium | Level sensor cleaning, Pump cleaning |
|  | `boiler` | Boiler | home | Boiler servicing, Chimney sweeping, Check heating circuit pressure, Check expansion vessel |
|  | `chiller` | Chiller | aquarium | Condenser cleaning |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | `circulation_pump` | Circulation pump | aquarium | Pump cleaning, Limpiar el soporte magnético y la fijación, Descalcificar la bomba, Sustituir el kit de piezas de desgaste |
|  | `co_detector` | Carbon monoxide detector | home | Test CO detector |
|  | `dishwasher` | Dishwasher | home | Dishwasher: clean the filter |
|  | `dryer` | Tumble dryer | home | Dryer: clean the condenser |
|  | `electrical_panel` | Electrical panel | home | Test residual-current device |
|  | `fan` | Cooling fan | aquarium | Fan cleaning |
|  | `fireplace` | Fireplace or stove | home | Chimney sweeping |
|  | `fridge` | Fridge | home | Fridge: defrost and clean rear grille, Fridge: replace water filter |
|  | `heat_pump` | Heat pump | home | Evaporator cleaning, Heat pump: clean the outdoor unit, Heat pump: clean the water circuit filter, Check heating circuit pressure, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
| <img src="../../equipment/categories/heater/thumb.webp" width="48" alt=""> | `heater` | Calentador | aquarium | Visual inspection, Heater test, Heater cleaning |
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
|  | `return_pump` | Return pump | aquarium | Limpiar la cesta de aspiración, Pump cleaning, Descalcificar la bomba, Sustituir el kit de piezas de desgaste |
|  | `robot_mower` | Robot mower | home | Robot mower: replace blades, Robot mower: winterize |
| <img src="../../equipment/categories/skimmer/thumb.webp" width="48" alt=""> | `skimmer` | Protein skimmer | aquarium | Limpiar el vaso colector, Limpiar el venturi y el tubo de aire, Limpiar el rotor de agujas, Descalcificar el cuerpo del skimmer, Sustituir el kit de piezas de desgaste |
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
<summary><b>Modelos de equipos</b> (7, por categoría y marca)</summary>

<details>
<summary><b>Calentador</b> (2)</summary>

<details>
<summary>Eheim (2)</summary>

|  | Modelo | Potencia | Tareas |
|---|---|---|---|
| <img src="../../equipment/items/eheim-thermocontrol-200/thumb.webp" width="48" alt=""> | thermocontrol 200 | 200 W | Visual inspection, Heater test, Heater cleaning |
| <img src="../../equipment/items/eheim-thermocontrol-300/thumb.webp" width="48" alt=""> | thermocontrol 300 | 300 W | Visual inspection, Heater test, Heater cleaning |

</details>

</details>

<details>
<summary><b>Circulation pump</b> (4)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modelo | Potencia | Tareas |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | SLW / MLW / SCP / SOW |  | Pump cleaning, Limpiar el soporte magnético y la fijación, Descalcificar la bomba, Sustituir el kit de piezas de desgaste |

</details>

<details>
<summary>Tunze (3)</summary>

|  | Modelo | Potencia | Tareas |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Silence / Silence PRO |  | Limpiar la cesta de aspiración, Pump cleaning, Descalcificar la bomba, Sustituir el kit de piezas de desgaste |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle nanostream |  | Pump cleaning, Limpiar el soporte magnético y la fijación, Descalcificar la bomba, Sustituir el kit de piezas de desgaste |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle stream / stream 3 |  | Pump cleaning, Limpiar el soporte magnético y la fijación, Descalcificar la bomba, Sustituir el kit de piezas de desgaste |

</details>

</details>

<details>
<summary><b>Return pump</b> (1)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modelo | Potencia | Tareas |
|---|---|---|---|
|  | DCP / MDP |  | Limpiar la cesta de aspiración, Pump cleaning, Descalcificar la bomba, Sustituir el kit de piezas de desgaste |

</details>

</details>

</details>

<details>
<summary><b>Tareas de mantenimiento</b> (106)</summary>

| Id | Tarea | Periodicidad | Icono |
|---|---|---|---|
| `ac_condensate_check` | Check condensate drain | 6 meses (3-12) | mdi:water-outline |
| `ac_exchanger_clean` | Clean and disinfect indoor coils | anual, 01/05 (-30 d) | mdi:spray |
| `ac_filters_clean` | Clean indoor unit filters | 1 mes (1-4) | mdi:air-filter |
| `ac_outdoor_clean` | Clean the outdoor unit | 6 meses (3-12) | mdi:hvac |
| `ac_remote_batteries` | Replace remote control batteries | 2 años (1-4) | mdi:battery |
| `ato_sensor_clean` | Level sensor cleaning | 1 mes (1-3) | mdi:water-plus |
| `boiler_service` | Boiler servicing | 1 año | mdi:water-boiler |
| `carbon_replace` | Sustituir el carbón activo | 4 semanas (2-9) | mdi:grain |
| `chiller_condenser_clean` | Condenser cleaning | 6 meses (3-12) | mdi:snowflake |
| `chimney_sweep` | Chimney sweeping | 1 año | mdi:fireplace |
| `co_detector_test` | Test CO detector | 1 mes (1-4) | mdi:molecule-co |
| `dishwasher_filter` | Dishwasher: clean the filter | 1 mes (1-4) | mdi:dishwasher |
| `dryer_condenser` | Dryer: clean the condenser | 1 mes (1-4) | mdi:tumble-dryer |
| `dusting` | Dusting and salt removal | 3 meses (2-4) | mdi:broom |
| `expansion_vessel_check` | Check expansion vessel | 1 año (1-2) | mdi:gauge-low |
| `fan_clean` | Fan cleaning | 3 meses (1-6) | mdi:fan |
| `fridge_defrost` | Fridge: defrost and clean rear grille | 1 año (1-2) | mdi:fridge-outline |
| `fridge_water_filter` | Fridge: replace water filter | 6 meses (3-12) | mdi:fridge |
| `glass_clean` | Limpiar los cristales | 7 días (3-21) | mdi:square-opacity |
| `gutters_clean` | Clean gutters | anual, 15/11 (-30 d) | mdi:home-roof |
| `heat_pump_evaporator_clean` | Evaporator cleaning | 12 meses (6-12) | mdi:heat-pump |
| `heater_clean` | Heater cleaning | 3 meses (1-6) | mdi:spray-bottle |
| `heater_test` | Heater test | 1 mes (1-3) | mdi:thermometer-check |
| `heating_power_flush` | Power flush the heating circuit | 5 años (2-10) | mdi:water-sync |
| `heating_pressure_check` | Check heating circuit pressure | 1 mes (1-4) | mdi:gauge |
| `heating_sludge_filter_clean` | Clean sludge / magnetic filter | anual, 01/09 (-30 d) | mdi:magnet |
| `hood_carbon_filter` | Range hood: replace carbon filter | 6 meses (3-12) | mdi:grain |
| `hood_grease_filter` | Range hood: clean grease filter | 1 mes (1-4) | mdi:stove |
| `hp_circuit_filter_clean` | Heat pump: clean the water circuit filter | 1 año (1-2) | mdi:filter |
| `hp_outdoor_clean` | Heat pump: clean the outdoor unit | 6 meses (3-12) | mdi:heat-pump-outline |
| `hvac_leak_check` | Refrigerant leak check | 1 año (1-2) | mdi:gauge |
| `hvac_pro_service` | Professional service (heat pump / AC 4–70 kW) | 2 años (1-4) | mdi:account-hard-hat |
| `icp_test` | Análisis ICP / test de agua en laboratorio | 3 meses (1-6) | mdi:flask-outline |
| `irrigation_controller_batteries` | Irrigation: replace controller batteries | anual, 01/04 (-30 d) | mdi:battery |
| `irrigation_prefilter` | Irrigation: clean the pre-filter | 1 mes (1-4) | mdi:sprinkler |
| `irrigation_restart` | Irrigation: restart | anual, 01/04 (-30 d) | mdi:sprinkler-variant |
| `irrigation_winterize` | Irrigation: purge before frost | anual, 01/11 (-30 d) | mdi:snowflake |
| `magnet_holder_clean` | Limpiar el soporte magnético y la fijación | 6 semanas (4-17) | mdi:magnet |
| `mower_blades` | Robot mower: replace blades | 2 meses (1-4) | mdi:robot-mower |
| `mower_winterize` | Robot mower: winterize | anual, 15/11 (-30 d) | mdi:robot-mower-outline |
| `needle_wheel_clean` | Limpiar el rotor de agujas | 2 meses (1-4) | mdi:fan |
| `pellet_stove_clean` | Pellet stove: empty ash pan, clean burn pot | 1 semana (1-4) | mdi:fireplace |
| `pool_cartridge_clean` | Clean filter cartridge | 2 semanas (1-4) | mdi:filter |
| `pool_cover_clean` | Clean pool cover | anual, 01/04 (-30 d) | mdi:window-shutter |
| `pool_dosing_strainer_replace` | Replace dosing pump strainer | 1 año (1-2) | mdi:filter-outline |
| `pool_dosing_tube_replace` | Replace peristaltic tube | 1 año (1-2) | mdi:pipe |
| `pool_ec_calibrate` | Calibrate EC probe | 3 meses (1-6) | mdi:tune-variant |
| `pool_ec_clean` | Clean EC probe | 1 mes (1-4) | mdi:test-tube-empty |
| `pool_filter_backwash` | Filter backwash | 2 semanas (1-4) | mdi:filter |
| `pool_glass_replace` | Replace filter glass media | 10 años (5-20) | mdi:grain |
| `pool_hp_condensate_check` | Check condensate drain | anual, 01/04 (-30 d) | mdi:water-outline |
| `pool_hp_cover` | Fit the winter cover | anual, 15/10 (-30 d) | mdi:umbrella-outline |
| `pool_hp_drain` | Drain the heat exchanger before winter | anual, 15/10 (-30 d) | mdi:water-off |
| `pool_hp_fittings_check` | Check fittings, leaks and flow switch | anual, 01/04 (-30 d) | mdi:pipe-leak |
| `pool_hp_flow_check` | Check flow rate and bypass setting | anual, 01/04 (-30 d) | mdi:valve |
| `pool_hp_pro_check` | Professional check (refrigerant, electrical) | 2 años (1-4) | mdi:account-hard-hat |
| `pool_orp_calibrate` | Calibrate ORP probe | 3 meses (1-6) | mdi:tune-variant |
| `pool_orp_clean` | Clean ORP probe | 1 mes (1-4) | mdi:test-tube-empty |
| `pool_ph_calibrate` | Calibrate pH probe | 3 meses (1-6) | mdi:tune-variant |
| `pool_ph_clean` | Clean pH probe | 1 mes (1-4) | mdi:test-tube-empty |
| `pool_prefilter_clean` | Pre-filter basket | 1 semana (1-4) | mdi:filter |
| `pool_prefilter_seal_check` | Check pre-filter lid and seal | 6 meses (3-12) | mdi:circle-outline |
| `pool_restart` | Pool restart | anual, 15/04 (-30 d) | mdi:pool |
| `pool_robot_brushes_check` | Robot: check brushes and tracks | 6 meses (3-12) | mdi:brush |
| `pool_robot_filter_clean` | Robot: clean the filter | 1 semana (1-4) | mdi:robot-vacuum |
| `pool_salt_cell_descale` | Descale salt chlorinator cell | 3 meses (1-6) | mdi:spray-bottle |
| `pool_salt_cell_replace` | Replace salt chlorinator cell | 5 años (2-10) | mdi:battery-sync |
| `pool_sand_replace` | Replace filter sand | 5 años (2-10) | mdi:grain |
| `pool_skimmer_baskets` | Empty skimmer baskets | 1 semana (1-4) | mdi:basket-outline |
| `pool_water_analysis` | Full water analysis (TA, TH, stabilizer) | 1 mes (1-4) | mdi:test-tube |
| `pool_waterline_clean` | Clean the waterline | 2 semanas (1-4) | mdi:waves |
| `pool_winterize` | Pool winterizing | anual, 15/10 (-30 d) | mdi:snowflake |
| `probe_calibrate` | Calibrar la sonda | 3 meses (1-6) | mdi:tune-variant |
| `probe_clean` | Limpiar la sonda | 2 meses (1-4) | mdi:test-tube |
| `pump_clean` | Pump cleaning | 3 meses (1-6) | mdi:pump |
| `pump_descale` | Descalcificar la bomba | 6 meses (3-12) | mdi:spray-bottle |
| `radiators_bleed` | Bleed radiators | anual, 01/10 (-30 d) | mdi:radiator |
| `rcd_test` | Test residual-current device | 6 meses (3-12) | mdi:flash-alert |
| `reactor_media_replace` | Reactor media replacement | 3 meses (1-6) | mdi:flask |
| `resin_replace` | Sustituir las resinas | 2 meses (1-4) | mdi:dots-hexagon |
| `rodi_filter_replace` | Sustituir los filtros RO/DI | 6 meses (3-12) | mdi:water-opacity |
| `sand_vacuum` | Sifonar el lecho de arena | 4 semanas (2-8) | mdi:vacuum |
| `skimmer_body_descale` | Descalcificar el cuerpo del skimmer | 6 meses (3-12) | mdi:spray-bottle |
| `skimmer_clean` | Skimmer cleaning | 1 semana (1-4) | mdi:flask-empty-outline |
| `skimmer_cup_clean` | Limpiar el vaso colector | 2 semanas (1-4) | mdi:cup-water |
| `smoke_detector_battery` | Replace smoke detector batteries | 1 año (1-2) | mdi:battery-alert |
| `smoke_detector_replace` | Replace smoke detector | 10 años (5-20) | mdi:smoke-detector-variant |
| `smoke_detector_test` | Test smoke detectors | 1 mes (1-4) | mdi:smoke-detector |
| `sock_replace` | Cambiar el calcetín de filtro | 7 días (3-21) | mdi:sack |
| `softener_salt_refill` | Softener salt | 4 semanas (1-8) | mdi:shaker-outline |
| `softener_service` | Softener servicing | 1 año (1-2) | mdi:wrench |
| `strainer_clean` | Limpiar la cesta de aspiración | 6 semanas (3-9) | mdi:filter-variant |
| `sump_clean` | Limpiar el sump | 3 meses (1-6) | mdi:waves-arrow-right |
| `thermostat_batteries` | Replace thermostat and radiator valve batteries | anual, 01/09 (-30 d) | mdi:battery-sync |
| `uv_lamp_replace` | UV lamp replacement | 12 meses (6-12) | mdi:lightbulb-on |
| `uv_quartz_clean` | Quartz sleeve cleaning | 6 meses (3-12) | mdi:spray-bottle |
| `venturi_clean` | Limpiar el venturi y el tubo de aire | 4 semanas (2-8) | mdi:weather-windy |
| `visual_inspection` | Visual inspection | 1 mes (1-3) | mdi:eye |
| `vmc_filter_replace` | Ventilation filters | 6 meses (3-12) | mdi:air-filter |
| `vmc_vent_clean` | Air vents cleaning | 12 meses (6-12) | mdi:hvac |
| `washer_maintenance` | Washing machine: clean drain filter, run a maintenance cycle | 3 meses (1-6) | mdi:washing-machine |
| `water_change` | Cambio de agua | 2 semanas (1-52) | mdi:water-sync |
| `water_filter_cartridge` | Replace water inlet filter cartridge | 6 meses (3-12) | mdi:water-opacity |
| `water_heater_descale` | Water heater: descale and check anode | 2 años (1-4) | mdi:water-boiler-alert |
| `water_heater_safety_valve` | Water heater: operate the safety group | 1 mes (1-4) | mdi:water-boiler |
| `wear_parts_replace` | Sustituir el kit de piezas de desgaste | 24 meses (12-36) | mdi:cog-refresh |

</details>

<details>
<summary><b>Suplementos</b> (120, 13 marcas, por tipo y marca)</summary>

<details>
<summary><b>KH</b> (16)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Component 2+ |  |
|  | KH Buffer |  |
| <img src="../../supplements/items/aqua-forest-kh-plus/thumb.webp" width="48" alt=""> | KH Plus | +0.05 dkh KH |

</details>

<details>
<summary>ATI (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-1/thumb.webp" width="48" alt=""> | Essential Pro 1 |  |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Reef Code B | +0.084 dkh KH |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Liquid alkalinity |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | B-Ionic Component 1 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Balling light KH |  |

</details>

<details>
<summary>LCA (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-kh-booster/thumb.webp" width="48" alt=""> | KH Booster |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-b/thumb.webp" width="48" alt=""> | Aragonite B |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-kh-alkalinity-foundation-b/thumb.webp" width="48" alt=""> | KH/Alkalinity (Foundation B) | +0.1 dkh KH |
|  | KH/Alkalinity (Powder) |  |

</details>

<details>
<summary>Seachem (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Reef Carbonate |  |
|  | Reef Fusion 2 | +0.123 dkh KH |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Balling B |  |
|  | Liquid Buffer |  |

</details>

</details>

<details>
<summary><b>Ca</b> (17)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/aqua-forest-ca-plus/thumb.webp" width="48" alt=""> | Ca Plus | +2.0 ppm Ca |
|  | Calcium |  |
|  | Component 1+ |  |

</details>

<details>
<summary>ATI (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-2/thumb.webp" width="48" alt=""> | Essential Pro 2 |  |

</details>

<details>
<summary>Brightwell (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Calcion | +1.514 ppm Ca |
|  | Liquid Reef |  |
|  | Reef Code A | +0.606 ppm Ca |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Liquid Calcium |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | B-Ionic Component 2 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Balling light Ca |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-a/thumb.webp" width="48" alt=""> | Aragonite A |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-calcium-foundation-a/thumb.webp" width="48" alt=""> | Calcium (Foundation A) | +2.0 ppm Ca |
|  | Calcium (Powder) |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Reef Calcium | +0.48 ppm Ca |
|  | Reef Complete | +1.6 ppm Ca |
|  | Reef Fusion 1 | +1.0 ppm Ca |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Balling A |  |

</details>

</details>

<details>
<summary><b>Mg</b> (12)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Component 3+ |  |
|  | Magnesium |  |
| <img src="../../supplements/items/aqua-forest-mg-plus/thumb.webp" width="48" alt=""> | Mg Plus | +1.0 ppm Mg |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Hydrate - MG | +0.738 ppm Mg |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Magnesium Mix |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | B-Ionic Magnesium |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Balling light Mg |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-c/thumb.webp" width="48" alt=""> | Aragonite C |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-magnesium-foundation-c/thumb.webp" width="48" alt=""> | Magnesium (Foundation C) | +1.0 ppm Mg |
|  | Magnesium (Powder) |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Balling C |  |
| <img src="../../supplements/items/tropic-marin-bio-magnesium/thumb.webp" width="48" alt=""> | Bio-Magnesium |  |

</details>

</details>

<details>
<summary><b>oligoelementos</b> (32)</summary>

<details>
<summary>Brightwell (5)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Ferrion | +0.038 ppm Fe |
|  | Koralcolor |  |
|  | Potassion | +0.795 ppm K |
|  | Replenish |  |
|  | Strontion |  |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Part C |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Transition elements |  |

</details>

<details>
<summary>Fauna Marine (6)</summary>

|  | Suplemento | 1 mL en 100 L |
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

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-iron-dtpa/thumb.webp" width="48" alt=""> | Iron DTPA |  |
| <img src="../../supplements/items/lca-micro-mix-premium/thumb.webp" width="48" alt=""> | Micro Mix Premium |  |
| <img src="../../supplements/items/lca-micro-mix-shrimp-safe/thumb.webp" width="48" alt=""> | Micro Mix Shrimp Safe |  |
| <img src="../../supplements/items/lca-np-free/thumb.webp" width="48" alt=""> | NP Free |  |
| <img src="../../supplements/items/lca-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.25 ppm K |

</details>

<details>
<summary>Quantum (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-kalium/thumb.webp" width="48" alt=""> | Bio Kalium |  |
| <img src="../../supplements/items/quantum-bio-metals/thumb.webp" width="48" alt=""> | Bio Metals |  |
| <img src="../../supplements/items/quantum-gbio-gen/thumb.webp" width="48" alt=""> | Gbio Gen |  |

</details>

<details>
<summary>Red Sea (5)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-bio-active-colors-d/thumb.webp" width="48" alt=""> | Bio Active (Colors D) |  |
| <img src="../../supplements/items/red-sea-iodine-colors-a/thumb.webp" width="48" alt=""> | Iodine (Colors A) | +0.03 ppm I |
| <img src="../../supplements/items/red-sea-iron-colors-c/thumb.webp" width="48" alt=""> | Iron (Colors C) | +0.02 ppm Fe |
| <img src="../../supplements/items/red-sea-potassium-colors-b/thumb.webp" width="48" alt=""> | Potassium (Colors B) | +1.75 ppm K |
| <img src="../../supplements/items/red-sea-reef-energy-plus/thumb.webp" width="48" alt=""> | Reef Energy Plus |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Reef Iodine |  |
|  | Reef Strontium |  |
|  | Reef Trace |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | A Element |  |
|  | K Element |  |
| <img src="../../supplements/items/tropic-marin-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.009 ppm K |

</details>

</details>

<details>
<summary><b>nutrientes</b> (13)</summary>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Transition elements plus |  |

</details>

<details>
<summary>LCA (8)</summary>

|  | Suplemento | 1 mL en 100 L |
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

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-no3po4-x/thumb.webp" width="48" alt=""> | NO3PO4-X |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Elimi-NP |  |
| <img src="../../supplements/items/tropic-marin-np-bacto-balance/thumb.webp" width="48" alt=""> | NP-Bacto-Balance |  |
|  | Plus-NP |  |

</details>

</details>

<details>
<summary><b>alimento</b> (7)</summary>

<details>
<summary>Brightwell (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | KoralAmino |  |
|  | Restore |  |

</details>

<details>
<summary>Fauna Marine (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Amin |  |
|  | Min S |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-enhance/thumb.webp" width="48" alt=""> | Bio enhance |  |

</details>

<details>
<summary>Seachem (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Reef Plus |  |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-amino-organic/thumb.webp" width="48" alt=""> | Amino Organic |  |

</details>

</details>

<details>
<summary><b>lote</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-program/thumb.webp" width="48" alt=""> | ReefCare |  |

</details>

</details>

<details>
<summary><b>salmuera</b> (1)</summary>

<details>
<summary>DIY (1)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/diy-brine/thumb.webp" width="48" alt=""> | Brine | salinidad (200 g/L) |

</details>

</details>

<details>
<summary><b>otro</b> (21)</summary>

<details>
<summary>LCA (11)</summary>

|  | Suplemento | 1 mL en 100 L |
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

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-part-1-calcium-magnesium/thumb.webp" width="48" alt=""> | Part 1: Calcium & Magnesium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-2-kh-alkalinity-ph-stabilizer/thumb.webp" width="48" alt=""> | Part 2: KH/Alkalinity &PH stabilizer |  |
| <img src="../../supplements/items/red-sea-reefcare-part-3-iodine-potassium/thumb.webp" width="48" alt=""> | Part 3: Iodine & Potassium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-4-iron-bioactive-elements/thumb.webp" width="48" alt=""> | Part 4: Iron & Bioactive elements |  |

</details>

<details>
<summary>Triton (4)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
|  | Core7 elements 1 |  |
|  | Core7 elements 2 |  |
|  | Core7 elements 3A |  |
|  | Core7 elements 3B |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Suplemento | 1 mL en 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-all-for-reef/thumb.webp" width="48" alt=""> | All-For-Reef |  |
| <img src="../../supplements/items/tropic-marin-carbo-calcium/thumb.webp" width="48" alt=""> | Carbo Calcium |  |

</details>

</details>

</details>

<details>
<summary><b>Parámetros del agua</b> (20, por categoría)</summary>

<details>
<summary><b>físico</b> (5)</summary>

| Símbolo | Parámetro | Unidad | Rango de arrecife |
|---|---|---|---|
| O2 | Dissolved oxygen | mg/L | 6-9 (7) |
| ORP | ORP | mV | 300-450 (380) |
| pH | pH | pH | 7.8-8.4 (8.2) |
| Sal | Salinity | ppt | 33-35 (35) |
| T | Temperature | °C | 24-27 (25.5) |

</details>

<details>
<summary><b>luz</b> (3)</summary>

| Símbolo | Parámetro | Unidad | Rango de arrecife |
|---|---|---|---|
| CCT | Colour temperature | K |  |
| Lux | Illuminance | lx |  |
| PAR | PAR | µmol/s·m² |  |

</details>

<details>
<summary><b>alcalinidad</b> (1)</summary>

| Símbolo | Parámetro | Unidad | Rango de arrecife |
|---|---|---|---|
| KH | Alkalinity | dKH | 7-8.5 (8) |

</details>

<details>
<summary><b>elemento mayor</b> (2)</summary>

| Símbolo | Parámetro | Unidad | Rango de arrecife |
|---|---|---|---|
| Ca | Calcium | ppm | 410-450 (430) |
| Mg | Magnesium | ppm | 1250-1400 (1340) |

</details>

<details>
<summary><b>elemento menor</b> (2)</summary>

| Símbolo | Parámetro | Unidad | Rango de arrecife |
|---|---|---|---|
| K | Potassium | ppm | 380-420 (400) |
| Sr | Strontium | ppm | 8-10 (9) |

</details>

<details>
<summary><b>oligoelemento</b> (2)</summary>

| Símbolo | Parámetro | Unidad | Rango de arrecife |
|---|---|---|---|
| I | Iodine | ppb | 40-80 (60) |
| Fe | Iron | ppb | 5-20 (5) |

</details>

<details>
<summary><b>nutriente</b> (5)</summary>

| Símbolo | Parámetro | Unidad | Rango de arrecife |
|---|---|---|---|
| NH3 | Ammonia (free) | ppm | 0-0.02 (0) |
| NH4 | Ammonium | ppm | 0-0.1 (0) |
| NO3 | Nitrate | ppm | 1-10 (5) |
| NO2 | Nitrite | ppm | 0-0.05 (0) |
| PO4 | Phosphate | ppm | 0.02-0.1 (0.05) |

</details>

</details>

<details>
<summary><b>Tests de agua</b> (12, 3 marcas, por parámetro y marca)</summary>

<details>
<summary><b>KH</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Marine KH Test | KH (valoración) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Reef Foundation Pro Alkalinity Test | KH (valoración) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | KH/Alkalinity Profi Test | KH (valoración) |

</details>

</details>

<details>
<summary><b>Ca</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Marine Calcium Test | Ca (valoración) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Reef Foundation Pro Calcium Test | Ca (valoración) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Calcium Profi Test | Ca (valoración) |

</details>

</details>

<details>
<summary><b>Mg</b> (2)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Reef Foundation Pro Magnesium Test | Mg (valoración) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Mg Profi Test | Mg (valoración) |

</details>

</details>

<details>
<summary><b>K</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Kalium Potassium Test (colour 2) | K (valoración) |

</details>

</details>

<details>
<summary><b>NO3</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Nitrate Test Kit | NO3 (lectura directa) |

</details>

</details>

<details>
<summary><b>I</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Marine Iodine Test | I (lectura directa) |

</details>

</details>

<details>
<summary><b>no2</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Test | Parámetros |
|---|---|---|
|  | Nitrite Test Kit | no2 (lectura directa) |

</details>

</details>

</details>

<!-- catalog:end -->

## Licencia

Datos e imágenes del catálogo: CC BY 4.0. Scripts: MIT. Véase [LICENSE.md](../../LICENSE.md).
