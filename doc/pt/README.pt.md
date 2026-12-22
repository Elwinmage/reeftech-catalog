# reeftech-catalog
> <a href="https://elwinmage.github.io/elwintech/pt/"><img src="https://raw.githubusercontent.com/Elwinmage/elwintech/main/assets/icones/ha-house-view-component.webp" height="24" align="absmiddle" alt="ElwinTech" /></a> Faz parte do [**ElwinTech**](https://elwinmage.github.io/elwintech/pt/) — toda a casa no Home Assistant, com a sua vista 3D animada: edifício, água, aquário, manutenção e infraestrutura.

[![GH-last-commit](https://img.shields.io/github/last-commit/Elwinmage/reeftech-catalog.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/commits/main)
[![CI](https://img.shields.io/github/actions/workflow/status/Elwinmage/reeftech-catalog/ci.yml?branch=main&style=flat-square&label=CI)](https://github.com/Elwinmage/reeftech-catalog/actions/workflows/ci.yml)
[![License: CC BY 4.0 / MIT](https://img.shields.io/badge/License-CC%20BY%204.0%20%2F%20MIT-yellow.svg?style=flat-square)](https://github.com/Elwinmage/reeftech-catalog/blob/main/LICENSE.md)

**Idiomas disponíveis:**
[<img src="https://flagcdn.com/48x36/fr.png" width="24" height="18" alt="Français" />](../fr/README.fr.md)
[<img src="https://flagcdn.com/48x36/gb.png" width="24" height="18" alt="English" />](../../README.md)
[<img src="https://flagcdn.com/48x36/es.png" width="24" height="18" alt="Español" />](../es/README.es.md)
[<img src="https://flagcdn.com/48x36/de.png" width="24" height="18" alt="Deutsch" />](../de/README.de.md)
[<img src="https://flagcdn.com/48x36/pl.png" width="24" height="18" alt="Polski" />](../pl/README.pl.md)
[<img src="https://flagcdn.com/48x36/pt.png" width="24" height="18" alt="Português" />](README.pt.md)
[<img src="https://flagcdn.com/48x36/it.png" width="24" height="18" alt="Italiano" />](../it/README.it.md)
[<img src="https://flagcdn.com/48x36/nl.png" width="24" height="18" alt="Nederlands" />](../nl/README.nl.md)

Catálogo de dados do ecossistema ReefTech: equipamentos não conectados com as suas
tarefas de manutenção, suplementos de dosagem, parâmetros de referência e testes de água. Acrescentar um modelo de aquecedor ou um novo
suplemento é um pull request aqui, não uma nova versão das integrações nem
dos cartões.

| Secção | Conteúdo | Descarregada por | Mostrada por |
|---|---|---|---|
| `equipment` | biblioteca de tarefas, categorias de equipamento (imagem genérica e tarefas), modelos de equipamento | [reef_maintenance](https://github.com/Elwinmage/ha-reef-maintenance-component) (âmbito `aquarium`), [maintenance_hub](https://github.com/Elwinmage/ha-maintenance-hub) (todos os âmbitos) | ha-reef-card (tomadas RSPower, vista de manutenção), cartão do maintenance hub |
| `supplements` | suplementos, imagens dos frascos, dados de dosagem | [redsea](https://github.com/Elwinmage/ha-reefbeat-component) | ha-reef-card (ReefDose) |
| `parameters` | parâmetros da água: unidade, intervalo de referência e, para os que o ReefDose consegue regular, os dados `regulation` (tolerância, maior correção diária, passo) | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component) | ha-reef-card (parâmetros do recife, ReefDose) |
| `water_tests` | kits de teste de água e medidores eletrónicos, com as tabelas de conversão das suas titulações e as cores das suas cartas de cores | [redsea](https://github.com/Elwinmage/ha-reefbeat-component), [reeftank](https://github.com/Elwinmage/ha-reeftank-component), [reef-colorimeter](https://github.com/Elwinmage/reef-colorimeter-firmware) | ha-reef-card (ReefDose) |

Os cartões nunca acedem à rede: as integrações descarregam as versões, verificam-nas,
guardam-nas em `<config>` e servem-nas localmente, com um
instantâneo incorporado para o primeiro arranque e para as instalações offline. O lado da integração
é escrito uma única vez em [`client/`](../../client) e copiado para cada integração por
`scripts/sync_client.py`. Ver [doc/consumers.md](../../doc/consumers.md).

## Estrutura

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

O nome de um ficheiro ou de uma pasta é o id da entrada. Os ids são **estáveis**: as
configurações dos utilizadores referem-se a eles, pelo que uma entrada nunca muda de nome, só é removida.

## Parâmetros

Um parâmetro tem uma `unit` de apresentação, um intervalo de referência `range` (`min`, `low`, `optimal`,
`high`, `max`) e, quando o ReefDose o consegue regular, um bloco `regulation` nessa
unidade: `tolerance` (diferença em relação ao alvo abaixo da qual nada é corrigido),
`max_rate` (maior correção por dia) e `step`. O alvo predefinido é
`range.optimal`; um parâmetro sem `regulation` não é proposto para
regulação. Os oligoelementos estão em ppb (iodo, ferro).

## Testes de água

Uma entrada é um produto (um kit, um medidor eletrónico) que mede um `parameter`
do catálogo de parâmetros, na unidade desse parâmetro (um único teste, mantido na
lista `tests` por causa do formato). Um kit que testa vários parâmetros é uma
entrada por parâmetro; dois intervalos do mesmo parâmetro são duas entradas.

- `method: direct`: o valor é lido (medidor, escala de cores). Um `range`
  opcional indica o que o teste consegue ler.
- `reaction_time_s` (opcional): segundos de espera entre o último reagente e
  a leitura, segundo as instruções do kit. Os leitores de cor usam-no para os
  seus temporizadores de reação.
- `method: titration`: o utilizador conta o reagente usado (`ml` ou `drops`) e
  a `table` do fabricante (pontos `amount -> value`) converte-o num valor;
  entre dois pontos o valor é interpolado linearmente, fora da tabela
  nada é extrapolado. O intervalo legível vem da tabela.
- As tabelas vêm dos manuais dos fabricantes; `verified: true` exige uma `source`.
  Um teste não verificado pode ser usado: o cartão mostra um aviso de que a sua tabela não
  foi verificada.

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

`client/catalog_conversion.py` faz a conversão para os consumidores.

## Equipamentos

- Os **âmbitos** (`aquarium`, `pool`, `home`) dizem onde vive um equipamento.
  O reef_maintenance fica com as entradas `aquarium`, o maintenance_hub fica com todas.
- Uma **categoria** funciona por si só: um equipamento ligado a «aquecedor» recebe logo
  uma imagem e as tarefas habituais de um aquecedor. Um **modelo** apenas a refina (imagem própria,
  potência nominal, outros intervalos).
- As **tarefas** são modelos partilhados (`equipment/tasks/`) com nomes e
  descrições em todas as línguas. As categorias e os modelos referem-se a elas e podem
  redefinir `schedule` e `regulatory`. Um modelo mantém as tarefas da sua categoria, salvo se
  `inherit_maintenance` for `false`.
- As **periodicidades** são `interval` (unidade `days`/`weeks`/`months`/`years`,
  com um valor predefinido e os limites dentro dos quais o utilizador pode escolher) ou `seasonal`
  (data de referência anual, tarefa devida `window_days` antes dela).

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

Os 95 suplementos do ha-reef-card (12 marcas, com as imagens dos seus frascos) vivem
aqui; o cartão já não os incorpora.

- `uid`: uid da cloud Red Sea (o cartão e o redsea procuram os suplementos através dele);
  `fullname`: `<marca> - <nome>` tal como a biblioteca ReefBeat o conhece. Ambos são
  únicos e nunca mudam.
- `name` é o nome do produto tal como impresso (não traduzido); `display_name` e
  `short_name` são as etiquetas da cabeça doseadora e da imagem do frasco.
- `sizes`: tamanhos de frasco em mL propostos para o volume do recipiente.
- `kind`: `kh`, `ca`, `mg`, `trace`, `nutrient`, `food`, `bundle`, `brine`,
  `other`.
- `bundle` (apenas o tipo `bundle`): as suas partes, cada uma outro suplemento do
  catálogo, com uma posição e uma razão de dosagem em relação à parte 1 (Red Sea ReefCare).
- `effects`: subida de um parâmetro para **1 mL em 100 L**, usada pela proposta
  automática de dose. Os valores fora de limites plausíveis são rejeitados pelas verificações.
- `verified`: dados de dosagem confirmados junto do fabricante, com uma `source`.
  Os efeitos não verificados nunca são usados nas propostas automáticas.
- `brine` (salmoura caseira) é o único tipo com `concentration_g_l` e o único
  autorizado a comandar a regulação da salinidade (`"regulation": ["salinity"]`); a sua
  subida é calculada a partir da concentração, pelo que não tem `effects`.

## Versões

*Actions → Release* publica uma secção ou as duas (`all`, a predefinição), com
uma versão do tipo `2026.11.0`. Cada secção mantém as suas próprias versões; com `all`, uma
secção sem alterações desde a sua versão anterior é ignorada.
`min_integration` recebe uma única lista para as duas secções (`redsea=2.1.0
reef_maintenance=0.3.0`), mantendo cada secção os seus próprios consumidores.

- `<section>-<version>`: os arquivos das entradas que mudaram, o manifesto
  e as notas. As entradas inalteradas continuam a apontar para a versão que as construiu,
  pelo que as integrações só descarregam o que mudou. **Nunca elimine uma versão
  numerada.**
- `<section>-latest`: apenas o `manifest.json` atual, num URL fixo.

Cada versão inclui também `schema.zip`: os esquemas JSON da secção (apenas
dados, nunca código), referidos pelo registo `schema` do manifesto. As ferramentas que
editam o catálogo verificam os seus rascunhos com os esquemas da versão que as
integrações têm instalada; as integrações que leem as entradas ignoram-no.

Depois de uma versão, execute `sync_client.py` para que a versão seguinte de cada
integração inclua um instantâneo incorporado atualizado.

O manifesto indica, para cada entrada, o seu tipo, âmbitos, arquivo, sha256, tamanho e a
versão que a alterou pela última vez, além da versão mais antiga de cada integração capaz
de ler a secção (`min_integration`).

## Verificações

```
pip install -r requirements.txt
pre-commit install                  # same checks as the CI, before each commit
python scripts/validate.py          # errors fail, warnings are listed
python scripts/validate.py --strict # warnings fail too
python scripts/readme_catalog.py    # refresh the lists of the READMEs (the CI does it after a merge)
pytest --cov=scripts --cov=client
python scripts/sync_client.py --base .. [--check]  # refresh the integrations' copies
```

Os avisos assinalam as traduções em falta de tarefas e equipamentos (`en` é
obrigatório, `fr de es it pl pt` esperados), as imagens em falta e os dados de dosagem
não verificados. Ver
[CONTRIBUTING.md](../../CONTRIBUTING.md) para acrescentar uma entrada.

## Conteúdo do catálogo

As listas abaixo são escritas por `scripts/readme_catalog.py` a partir do próprio
catálogo. O workflow *README lists* atualiza-as depois de cada merge em `main`,
pelo que um pull request só acrescenta a pasta da sua entrada.

<!-- catalog:begin -->
<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->

<details>
<summary><b>Categorias de equipamento</b> (43)</summary>

|  | Id | Categoria | Âmbitos | Tarefas predefinidas |
|---|---|---|---|---|
|  | `air_conditioner` | Air conditioner | home | Clean indoor unit filters, Clean and disinfect indoor coils, Clean the outdoor unit, Check condensate drain, Replace remote control batteries, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
|  | `aquarium` | Aquarium (routine) | aquarium | Mudança de água, Limpar os vidros, Análise ICP / teste de água em laboratório, Substituir os filtros RO/DI, Limpar a sump, Aspirar o leito de areia |
|  | `ato_pump` | Top-off pump | aquarium | Level sensor cleaning, Pump cleaning |
|  | `boiler` | Boiler | home | Boiler servicing, Chimney sweeping, Check heating circuit pressure, Check expansion vessel |
|  | `chiller` | Chiller | aquarium | Condenser cleaning |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | `circulation_pump` | Circulation pump | aquarium | Pump cleaning, Limpar o suporte magnético e a fixação, Descalcificar a bomba, Substituir o kit de peças de desgaste |
|  | `co_detector` | Carbon monoxide detector | home | Test CO detector |
|  | `dishwasher` | Dishwasher | home | Dishwasher: clean the filter |
|  | `dryer` | Tumble dryer | home | Dryer: clean the condenser |
|  | `electrical_panel` | Electrical panel | home | Test residual-current device |
|  | `fan` | Cooling fan | aquarium | Fan cleaning |
|  | `fireplace` | Fireplace or stove | home | Chimney sweeping |
|  | `fridge` | Fridge | home | Fridge: defrost and clean rear grille, Fridge: replace water filter |
|  | `heat_pump` | Heat pump | home | Evaporator cleaning, Heat pump: clean the outdoor unit, Heat pump: clean the water circuit filter, Check heating circuit pressure, Professional service (heat pump / AC 4–70 kW), Refrigerant leak check |
| <img src="../../equipment/categories/heater/thumb.webp" width="48" alt=""> | `heater` | Aquecedor | aquarium | Visual inspection, Heater test, Heater cleaning |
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
|  | `return_pump` | Return pump | aquarium | Limpar o cesto de aspiração, Pump cleaning, Descalcificar a bomba, Substituir o kit de peças de desgaste |
|  | `robot_mower` | Robot mower | home | Robot mower: replace blades, Robot mower: winterize |
| <img src="../../equipment/categories/skimmer/thumb.webp" width="48" alt=""> | `skimmer` | Protein skimmer | aquarium | Limpar o copo coletor, Limpar o venturi e o tubo de ar, Limpar o rotor de agulhas, Descalcificar o corpo do escumador, Substituir o kit de peças de desgaste |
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
<summary><b>Modelos de equipamento</b> (7, por categoria e marca)</summary>

<details>
<summary><b>Aquecedor</b> (2)</summary>

<details>
<summary>Eheim (2)</summary>

|  | Modelo | Potência | Tarefas |
|---|---|---|---|
| <img src="../../equipment/items/eheim-thermocontrol-200/thumb.webp" width="48" alt=""> | thermocontrol 200 | 200 W | Visual inspection, Heater test, Heater cleaning |
| <img src="../../equipment/items/eheim-thermocontrol-300/thumb.webp" width="48" alt=""> | thermocontrol 300 | 300 W | Visual inspection, Heater test, Heater cleaning |

</details>

</details>

<details>
<summary><b>Circulation pump</b> (4)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modelo | Potência | Tarefas |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | SLW / MLW / SCP / SOW |  | Pump cleaning, Limpar o suporte magnético e a fixação, Descalcificar a bomba, Substituir o kit de peças de desgaste |

</details>

<details>
<summary>Tunze (3)</summary>

|  | Modelo | Potência | Tarefas |
|---|---|---|---|
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Silence / Silence PRO |  | Limpar o cesto de aspiração, Pump cleaning, Descalcificar a bomba, Substituir o kit de peças de desgaste |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle nanostream |  | Pump cleaning, Limpar o suporte magnético e a fixação, Descalcificar a bomba, Substituir o kit de peças de desgaste |
| <img src="../../equipment/categories/circulation_pump/thumb.webp" width="48" alt=""> | Turbelle stream / stream 3 |  | Pump cleaning, Limpar o suporte magnético e a fixação, Descalcificar a bomba, Substituir o kit de peças de desgaste |

</details>

</details>

<details>
<summary><b>Return pump</b> (1)</summary>

<details>
<summary>Jebao (1)</summary>

|  | Modelo | Potência | Tarefas |
|---|---|---|---|
|  | DCP / MDP |  | Limpar o cesto de aspiração, Pump cleaning, Descalcificar a bomba, Substituir o kit de peças de desgaste |

</details>

</details>

</details>

<details>
<summary><b>Tarefas de manutenção</b> (106)</summary>

| Id | Tarefa | Periodicidade | Ícone |
|---|---|---|---|
| `ac_condensate_check` | Check condensate drain | 6 meses (3-12) | mdi:water-outline |
| `ac_exchanger_clean` | Clean and disinfect indoor coils | anual, 01/05 (-30 d) | mdi:spray |
| `ac_filters_clean` | Clean indoor unit filters | 1 mês (1-4) | mdi:air-filter |
| `ac_outdoor_clean` | Clean the outdoor unit | 6 meses (3-12) | mdi:hvac |
| `ac_remote_batteries` | Replace remote control batteries | 2 anos (1-4) | mdi:battery |
| `ato_sensor_clean` | Level sensor cleaning | 1 mês (1-3) | mdi:water-plus |
| `boiler_service` | Boiler servicing | 1 ano | mdi:water-boiler |
| `carbon_replace` | Substituir o carvão ativado | 4 semanas (2-9) | mdi:grain |
| `chiller_condenser_clean` | Condenser cleaning | 6 meses (3-12) | mdi:snowflake |
| `chimney_sweep` | Chimney sweeping | 1 ano | mdi:fireplace |
| `co_detector_test` | Test CO detector | 1 mês (1-4) | mdi:molecule-co |
| `dishwasher_filter` | Dishwasher: clean the filter | 1 mês (1-4) | mdi:dishwasher |
| `dryer_condenser` | Dryer: clean the condenser | 1 mês (1-4) | mdi:tumble-dryer |
| `dusting` | Dusting and salt removal | 3 meses (2-4) | mdi:broom |
| `expansion_vessel_check` | Check expansion vessel | 1 ano (1-2) | mdi:gauge-low |
| `fan_clean` | Fan cleaning | 3 meses (1-6) | mdi:fan |
| `fridge_defrost` | Fridge: defrost and clean rear grille | 1 ano (1-2) | mdi:fridge-outline |
| `fridge_water_filter` | Fridge: replace water filter | 6 meses (3-12) | mdi:fridge |
| `glass_clean` | Limpar os vidros | 7 dias (3-21) | mdi:square-opacity |
| `gutters_clean` | Clean gutters | anual, 15/11 (-30 d) | mdi:home-roof |
| `heat_pump_evaporator_clean` | Evaporator cleaning | 12 meses (6-12) | mdi:heat-pump |
| `heater_clean` | Heater cleaning | 3 meses (1-6) | mdi:spray-bottle |
| `heater_test` | Heater test | 1 mês (1-3) | mdi:thermometer-check |
| `heating_power_flush` | Power flush the heating circuit | 5 anos (2-10) | mdi:water-sync |
| `heating_pressure_check` | Check heating circuit pressure | 1 mês (1-4) | mdi:gauge |
| `heating_sludge_filter_clean` | Clean sludge / magnetic filter | anual, 01/09 (-30 d) | mdi:magnet |
| `hood_carbon_filter` | Range hood: replace carbon filter | 6 meses (3-12) | mdi:grain |
| `hood_grease_filter` | Range hood: clean grease filter | 1 mês (1-4) | mdi:stove |
| `hp_circuit_filter_clean` | Heat pump: clean the water circuit filter | 1 ano (1-2) | mdi:filter |
| `hp_outdoor_clean` | Heat pump: clean the outdoor unit | 6 meses (3-12) | mdi:heat-pump-outline |
| `hvac_leak_check` | Refrigerant leak check | 1 ano (1-2) | mdi:gauge |
| `hvac_pro_service` | Professional service (heat pump / AC 4–70 kW) | 2 anos (1-4) | mdi:account-hard-hat |
| `icp_test` | Análise ICP / teste de água em laboratório | 3 meses (1-6) | mdi:flask-outline |
| `irrigation_controller_batteries` | Irrigation: replace controller batteries | anual, 01/04 (-30 d) | mdi:battery |
| `irrigation_prefilter` | Irrigation: clean the pre-filter | 1 mês (1-4) | mdi:sprinkler |
| `irrigation_restart` | Irrigation: restart | anual, 01/04 (-30 d) | mdi:sprinkler-variant |
| `irrigation_winterize` | Irrigation: purge before frost | anual, 01/11 (-30 d) | mdi:snowflake |
| `magnet_holder_clean` | Limpar o suporte magnético e a fixação | 6 semanas (4-17) | mdi:magnet |
| `mower_blades` | Robot mower: replace blades | 2 meses (1-4) | mdi:robot-mower |
| `mower_winterize` | Robot mower: winterize | anual, 15/11 (-30 d) | mdi:robot-mower-outline |
| `needle_wheel_clean` | Limpar o rotor de agulhas | 2 meses (1-4) | mdi:fan |
| `pellet_stove_clean` | Pellet stove: empty ash pan, clean burn pot | 1 semana (1-4) | mdi:fireplace |
| `pool_cartridge_clean` | Clean filter cartridge | 2 semanas (1-4) | mdi:filter |
| `pool_cover_clean` | Clean pool cover | anual, 01/04 (-30 d) | mdi:window-shutter |
| `pool_dosing_strainer_replace` | Replace dosing pump strainer | 1 ano (1-2) | mdi:filter-outline |
| `pool_dosing_tube_replace` | Replace peristaltic tube | 1 ano (1-2) | mdi:pipe |
| `pool_ec_calibrate` | Calibrate EC probe | 3 meses (1-6) | mdi:tune-variant |
| `pool_ec_clean` | Clean EC probe | 1 mês (1-4) | mdi:test-tube-empty |
| `pool_filter_backwash` | Filter backwash | 2 semanas (1-4) | mdi:filter |
| `pool_glass_replace` | Replace filter glass media | 10 anos (5-20) | mdi:grain |
| `pool_hp_condensate_check` | Check condensate drain | anual, 01/04 (-30 d) | mdi:water-outline |
| `pool_hp_cover` | Fit the winter cover | anual, 15/10 (-30 d) | mdi:umbrella-outline |
| `pool_hp_drain` | Drain the heat exchanger before winter | anual, 15/10 (-30 d) | mdi:water-off |
| `pool_hp_fittings_check` | Check fittings, leaks and flow switch | anual, 01/04 (-30 d) | mdi:pipe-leak |
| `pool_hp_flow_check` | Check flow rate and bypass setting | anual, 01/04 (-30 d) | mdi:valve |
| `pool_hp_pro_check` | Professional check (refrigerant, electrical) | 2 anos (1-4) | mdi:account-hard-hat |
| `pool_orp_calibrate` | Calibrate ORP probe | 3 meses (1-6) | mdi:tune-variant |
| `pool_orp_clean` | Clean ORP probe | 1 mês (1-4) | mdi:test-tube-empty |
| `pool_ph_calibrate` | Calibrate pH probe | 3 meses (1-6) | mdi:tune-variant |
| `pool_ph_clean` | Clean pH probe | 1 mês (1-4) | mdi:test-tube-empty |
| `pool_prefilter_clean` | Pre-filter basket | 1 semana (1-4) | mdi:filter |
| `pool_prefilter_seal_check` | Check pre-filter lid and seal | 6 meses (3-12) | mdi:circle-outline |
| `pool_restart` | Pool restart | anual, 15/04 (-30 d) | mdi:pool |
| `pool_robot_brushes_check` | Robot: check brushes and tracks | 6 meses (3-12) | mdi:brush |
| `pool_robot_filter_clean` | Robot: clean the filter | 1 semana (1-4) | mdi:robot-vacuum |
| `pool_salt_cell_descale` | Descale salt chlorinator cell | 3 meses (1-6) | mdi:spray-bottle |
| `pool_salt_cell_replace` | Replace salt chlorinator cell | 5 anos (2-10) | mdi:battery-sync |
| `pool_sand_replace` | Replace filter sand | 5 anos (2-10) | mdi:grain |
| `pool_skimmer_baskets` | Empty skimmer baskets | 1 semana (1-4) | mdi:basket-outline |
| `pool_water_analysis` | Full water analysis (TA, TH, stabilizer) | 1 mês (1-4) | mdi:test-tube |
| `pool_waterline_clean` | Clean the waterline | 2 semanas (1-4) | mdi:waves |
| `pool_winterize` | Pool winterizing | anual, 15/10 (-30 d) | mdi:snowflake |
| `probe_calibrate` | Calibrar a sonda | 3 meses (1-6) | mdi:tune-variant |
| `probe_clean` | Limpar a sonda | 2 meses (1-4) | mdi:test-tube |
| `pump_clean` | Pump cleaning | 3 meses (1-6) | mdi:pump |
| `pump_descale` | Descalcificar a bomba | 6 meses (3-12) | mdi:spray-bottle |
| `radiators_bleed` | Bleed radiators | anual, 01/10 (-30 d) | mdi:radiator |
| `rcd_test` | Test residual-current device | 6 meses (3-12) | mdi:flash-alert |
| `reactor_media_replace` | Reactor media replacement | 3 meses (1-6) | mdi:flask |
| `resin_replace` | Substituir as resinas | 2 meses (1-4) | mdi:dots-hexagon |
| `rodi_filter_replace` | Substituir os filtros RO/DI | 6 meses (3-12) | mdi:water-opacity |
| `sand_vacuum` | Aspirar o leito de areia | 4 semanas (2-8) | mdi:vacuum |
| `skimmer_body_descale` | Descalcificar o corpo do escumador | 6 meses (3-12) | mdi:spray-bottle |
| `skimmer_clean` | Skimmer cleaning | 1 semana (1-4) | mdi:flask-empty-outline |
| `skimmer_cup_clean` | Limpar o copo coletor | 2 semanas (1-4) | mdi:cup-water |
| `smoke_detector_battery` | Replace smoke detector batteries | 1 ano (1-2) | mdi:battery-alert |
| `smoke_detector_replace` | Replace smoke detector | 10 anos (5-20) | mdi:smoke-detector-variant |
| `smoke_detector_test` | Test smoke detectors | 1 mês (1-4) | mdi:smoke-detector |
| `sock_replace` | Mudar a meia filtrante | 7 dias (3-21) | mdi:sack |
| `softener_salt_refill` | Softener salt | 4 semanas (1-8) | mdi:shaker-outline |
| `softener_service` | Softener servicing | 1 ano (1-2) | mdi:wrench |
| `strainer_clean` | Limpar o cesto de aspiração | 6 semanas (3-9) | mdi:filter-variant |
| `sump_clean` | Limpar a sump | 3 meses (1-6) | mdi:waves-arrow-right |
| `thermostat_batteries` | Replace thermostat and radiator valve batteries | anual, 01/09 (-30 d) | mdi:battery-sync |
| `uv_lamp_replace` | UV lamp replacement | 12 meses (6-12) | mdi:lightbulb-on |
| `uv_quartz_clean` | Quartz sleeve cleaning | 6 meses (3-12) | mdi:spray-bottle |
| `venturi_clean` | Limpar o venturi e o tubo de ar | 4 semanas (2-8) | mdi:weather-windy |
| `visual_inspection` | Visual inspection | 1 mês (1-3) | mdi:eye |
| `vmc_filter_replace` | Ventilation filters | 6 meses (3-12) | mdi:air-filter |
| `vmc_vent_clean` | Air vents cleaning | 12 meses (6-12) | mdi:hvac |
| `washer_maintenance` | Washing machine: clean drain filter, run a maintenance cycle | 3 meses (1-6) | mdi:washing-machine |
| `water_change` | Mudança de água | 2 semanas (1-52) | mdi:water-sync |
| `water_filter_cartridge` | Replace water inlet filter cartridge | 6 meses (3-12) | mdi:water-opacity |
| `water_heater_descale` | Water heater: descale and check anode | 2 anos (1-4) | mdi:water-boiler-alert |
| `water_heater_safety_valve` | Water heater: operate the safety group | 1 mês (1-4) | mdi:water-boiler |
| `wear_parts_replace` | Substituir o kit de peças de desgaste | 24 meses (12-36) | mdi:cog-refresh |

</details>

<details>
<summary><b>Suplementos</b> (120, 13 marcas, por tipo e marca)</summary>

<details>
<summary><b>KH</b> (16)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Component 2+ |  |
|  | KH Buffer |  |
| <img src="../../supplements/items/aqua-forest-kh-plus/thumb.webp" width="48" alt=""> | KH Plus | +0.05 dkh KH |

</details>

<details>
<summary>ATI (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-1/thumb.webp" width="48" alt=""> | Essential Pro 1 |  |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Reef Code B | +0.084 dkh KH |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Liquid alkalinity |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | B-Ionic Component 1 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Balling light KH |  |

</details>

<details>
<summary>LCA (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-kh-booster/thumb.webp" width="48" alt=""> | KH Booster |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-b/thumb.webp" width="48" alt=""> | Aragonite B |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-kh-alkalinity-foundation-b/thumb.webp" width="48" alt=""> | KH/Alkalinity (Foundation B) | +0.1 dkh KH |
|  | KH/Alkalinity (Powder) |  |

</details>

<details>
<summary>Seachem (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Reef Carbonate |  |
|  | Reef Fusion 2 | +0.123 dkh KH |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Balling B |  |
|  | Liquid Buffer |  |

</details>

</details>

<details>
<summary><b>Ca</b> (17)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/aqua-forest-ca-plus/thumb.webp" width="48" alt=""> | Ca Plus | +2.0 ppm Ca |
|  | Calcium |  |
|  | Component 1+ |  |

</details>

<details>
<summary>ATI (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/ati-essential-pro-2/thumb.webp" width="48" alt=""> | Essential Pro 2 |  |

</details>

<details>
<summary>Brightwell (3)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Calcion | +1.514 ppm Ca |
|  | Liquid Reef |  |
|  | Reef Code A | +0.606 ppm Ca |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Liquid Calcium |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | B-Ionic Component 2 |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Balling light Ca |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-a/thumb.webp" width="48" alt=""> | Aragonite A |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-calcium-foundation-a/thumb.webp" width="48" alt=""> | Calcium (Foundation A) | +2.0 ppm Ca |
|  | Calcium (Powder) |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Reef Calcium | +0.48 ppm Ca |
|  | Reef Complete | +1.6 ppm Ca |
|  | Reef Fusion 1 | +1.0 ppm Ca |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Balling A |  |

</details>

</details>

<details>
<summary><b>Mg</b> (12)</summary>

<details>
<summary>Aqua Forest (3)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Component 3+ |  |
|  | Magnesium |  |
| <img src="../../supplements/items/aqua-forest-mg-plus/thumb.webp" width="48" alt=""> | Mg Plus | +1.0 ppm Mg |

</details>

<details>
<summary>Brightwell (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Hydrate - MG | +0.738 ppm Mg |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Magnesium Mix |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | B-Ionic Magnesium |  |

</details>

<details>
<summary>Fauna Marine (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Balling light Mg |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-aragonite-c/thumb.webp" width="48" alt=""> | Aragonite C |  |

</details>

<details>
<summary>Red Sea (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-magnesium-foundation-c/thumb.webp" width="48" alt=""> | Magnesium (Foundation C) | +1.0 ppm Mg |
|  | Magnesium (Powder) |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Balling C |  |
| <img src="../../supplements/items/tropic-marin-bio-magnesium/thumb.webp" width="48" alt=""> | Bio-Magnesium |  |

</details>

</details>

<details>
<summary><b>oligoelementos</b> (32)</summary>

<details>
<summary>Brightwell (5)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Ferrion | +0.038 ppm Fe |
|  | Koralcolor |  |
|  | Potassion | +0.795 ppm K |
|  | Replenish |  |
|  | Strontion |  |

</details>

<details>
<summary>BRS (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Part C |  |

</details>

<details>
<summary>ESV (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Transition elements |  |

</details>

<details>
<summary>Fauna Marine (6)</summary>

|  | Suplemento | 1 mL em 100 L |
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

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/lca-iron-dtpa/thumb.webp" width="48" alt=""> | Iron DTPA |  |
| <img src="../../supplements/items/lca-micro-mix-premium/thumb.webp" width="48" alt=""> | Micro Mix Premium |  |
| <img src="../../supplements/items/lca-micro-mix-shrimp-safe/thumb.webp" width="48" alt=""> | Micro Mix Shrimp Safe |  |
| <img src="../../supplements/items/lca-np-free/thumb.webp" width="48" alt=""> | NP Free |  |
| <img src="../../supplements/items/lca-potassium/thumb.webp" width="48" alt=""> | Potassium | +1.25 ppm K |

</details>

<details>
<summary>Quantum (3)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-kalium/thumb.webp" width="48" alt=""> | Bio Kalium |  |
| <img src="../../supplements/items/quantum-bio-metals/thumb.webp" width="48" alt=""> | Bio Metals |  |
| <img src="../../supplements/items/quantum-gbio-gen/thumb.webp" width="48" alt=""> | Gbio Gen |  |

</details>

<details>
<summary>Red Sea (5)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-bio-active-colors-d/thumb.webp" width="48" alt=""> | Bio Active (Colors D) |  |
| <img src="../../supplements/items/red-sea-iodine-colors-a/thumb.webp" width="48" alt=""> | Iodine (Colors A) | +0.03 ppm I |
| <img src="../../supplements/items/red-sea-iron-colors-c/thumb.webp" width="48" alt=""> | Iron (Colors C) | +0.02 ppm Fe |
| <img src="../../supplements/items/red-sea-potassium-colors-b/thumb.webp" width="48" alt=""> | Potassium (Colors B) | +1.75 ppm K |
| <img src="../../supplements/items/red-sea-reef-energy-plus/thumb.webp" width="48" alt=""> | Reef Energy Plus |  |

</details>

<details>
<summary>Seachem (3)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Reef Iodine |  |
|  | Reef Strontium |  |
|  | Reef Trace |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Suplemento | 1 mL em 100 L |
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

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Transition elements plus |  |

</details>

<details>
<summary>LCA (8)</summary>

|  | Suplemento | 1 mL em 100 L |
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

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-no3po4-x/thumb.webp" width="48" alt=""> | NO3PO4-X |  |

</details>

<details>
<summary>Tropic Marin (3)</summary>

|  | Suplemento | 1 mL em 100 L |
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

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | KoralAmino |  |
|  | Restore |  |

</details>

<details>
<summary>Fauna Marine (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Amin |  |
|  | Min S |  |

</details>

<details>
<summary>Quantum (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/quantum-bio-enhance/thumb.webp" width="48" alt=""> | Bio enhance |  |

</details>

<details>
<summary>Seachem (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Reef Plus |  |

</details>

<details>
<summary>Tropic Marin (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-amino-organic/thumb.webp" width="48" alt=""> | Amino Organic |  |

</details>

</details>

<details>
<summary><b>conjunto</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-program/thumb.webp" width="48" alt=""> | ReefCare |  |

</details>

</details>

<details>
<summary><b>salmoura</b> (1)</summary>

<details>
<summary>DIY (1)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/diy-brine/thumb.webp" width="48" alt=""> | Brine | salinidade (200 g/L) |

</details>

</details>

<details>
<summary><b>outro</b> (21)</summary>

<details>
<summary>LCA (11)</summary>

|  | Suplemento | 1 mL em 100 L |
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

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/red-sea-reefcare-part-1-calcium-magnesium/thumb.webp" width="48" alt=""> | Part 1: Calcium & Magnesium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-2-kh-alkalinity-ph-stabilizer/thumb.webp" width="48" alt=""> | Part 2: KH/Alkalinity &PH stabilizer |  |
| <img src="../../supplements/items/red-sea-reefcare-part-3-iodine-potassium/thumb.webp" width="48" alt=""> | Part 3: Iodine & Potassium |  |
| <img src="../../supplements/items/red-sea-reefcare-part-4-iron-bioactive-elements/thumb.webp" width="48" alt=""> | Part 4: Iron & Bioactive elements |  |

</details>

<details>
<summary>Triton (4)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
|  | Core7 elements 1 |  |
|  | Core7 elements 2 |  |
|  | Core7 elements 3A |  |
|  | Core7 elements 3B |  |

</details>

<details>
<summary>Tropic Marin (2)</summary>

|  | Suplemento | 1 mL em 100 L |
|---|---|---|
| <img src="../../supplements/items/tropic-marin-all-for-reef/thumb.webp" width="48" alt=""> | All-For-Reef |  |
| <img src="../../supplements/items/tropic-marin-carbo-calcium/thumb.webp" width="48" alt=""> | Carbo Calcium |  |

</details>

</details>

</details>

<details>
<summary><b>Parâmetros da água</b> (20, por categoria)</summary>

<details>
<summary><b>físico</b> (5)</summary>

| Símbolo | Parâmetro | Unidade | Intervalo de recife |
|---|---|---|---|
| O2 | Dissolved oxygen | mg/L | 6-9 (7) |
| ORP | ORP | mV | 300-450 (380) |
| pH | pH | pH | 7.8-8.4 (8.2) |
| Sal | Salinity | ppt | 33-35 (35) |
| T | Temperature | °C | 24-27 (25.5) |

</details>

<details>
<summary><b>luz</b> (3)</summary>

| Símbolo | Parâmetro | Unidade | Intervalo de recife |
|---|---|---|---|
| CCT | Colour temperature | K |  |
| Lux | Illuminance | lx |  |
| PAR | PAR | µmol/s·m² |  |

</details>

<details>
<summary><b>alcalinidade</b> (1)</summary>

| Símbolo | Parâmetro | Unidade | Intervalo de recife |
|---|---|---|---|
| KH | Alkalinity | dKH | 7-8.5 (8) |

</details>

<details>
<summary><b>elemento maior</b> (2)</summary>

| Símbolo | Parâmetro | Unidade | Intervalo de recife |
|---|---|---|---|
| Ca | Calcium | ppm | 410-450 (430) |
| Mg | Magnesium | ppm | 1250-1400 (1340) |

</details>

<details>
<summary><b>elemento menor</b> (2)</summary>

| Símbolo | Parâmetro | Unidade | Intervalo de recife |
|---|---|---|---|
| K | Potassium | ppm | 380-420 (400) |
| Sr | Strontium | ppm | 8-10 (9) |

</details>

<details>
<summary><b>oligoelemento</b> (2)</summary>

| Símbolo | Parâmetro | Unidade | Intervalo de recife |
|---|---|---|---|
| I | Iodine | ppb | 40-80 (60) |
| Fe | Iron | ppb | 5-20 (5) |

</details>

<details>
<summary><b>nutriente</b> (5)</summary>

| Símbolo | Parâmetro | Unidade | Intervalo de recife |
|---|---|---|---|
| NH3 | Ammonia (free) | ppm | 0-0.02 (0) |
| NH4 | Ammonium | ppm | 0-0.1 (0) |
| NO3 | Nitrate | ppm | 1-10 (5) |
| NO2 | Nitrite | ppm | 0-0.05 (0) |
| PO4 | Phosphate | ppm | 0.02-0.1 (0.05) |

</details>

</details>

<details>
<summary><b>Testes de água</b> (12, 3 marcas, por parâmetro e marca)</summary>

<details>
<summary><b>KH</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Marine KH Test | KH (titulação) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Reef Foundation Pro Alkalinity Test | KH (titulação) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | KH/Alkalinity Profi Test | KH (titulação) |

</details>

</details>

<details>
<summary><b>Ca</b> (3)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Marine Calcium Test | Ca (titulação) |

</details>

<details>
<summary>Red Sea (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Reef Foundation Pro Calcium Test | Ca (titulação) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Calcium Profi Test | Ca (titulação) |

</details>

</details>

<details>
<summary><b>Mg</b> (2)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Reef Foundation Pro Magnesium Test | Mg (titulação) |

</details>

<details>
<summary>Salifert (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Mg Profi Test | Mg (titulação) |

</details>

</details>

<details>
<summary><b>K</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Kalium Potassium Test (colour 2) | K (titulação) |

</details>

</details>

<details>
<summary><b>NO3</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Nitrate Test Kit | NO3 (leitura direta) |

</details>

</details>

<details>
<summary><b>I</b> (1)</summary>

<details>
<summary>Colombo (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Marine Iodine Test | I (leitura direta) |

</details>

</details>

<details>
<summary><b>no2</b> (1)</summary>

<details>
<summary>Red Sea (1)</summary>

|  | Teste | Parâmetros |
|---|---|---|
|  | Nitrite Test Kit | no2 (leitura direta) |

</details>

</details>

</details>

<!-- catalog:end -->

## Licença

Dados e imagens do catálogo: CC BY 4.0. Scripts: MIT. Ver [LICENSE.md](../../LICENSE.md).
