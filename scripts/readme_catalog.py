"""Write the lists of the catalog into README.md and into its translations.

The equipment categories, equipment models, maintenance tasks, supplements,
parameters and water tests of the catalog are listed, with their visuals,
between two markers of the README; the rest of the file is left alone:

    <!-- catalog:begin -->
    ...generated...
    <!-- catalog:end -->

    python scripts/readme_catalog.py [--root .] [--check]

README.md is written in English; every doc/<lang>/README.<lang>.md that exists
gets the same lists in its own language (labels from TEXTS, names from the
catalog, English where an entry has no name in that language).

--check writes nothing and fails when a README is not up to date (CI and
pre-commit), so a new entry never lands without its line in the README.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from catalog import read_json

BEGIN = "<!-- catalog:begin -->"
END = "<!-- catalog:end -->"

# Size of the visuals in the tables, in pixels
THUMB_WIDTH = 48

# Languages of the translations, each in doc/<lang>/README.<lang>.md
LANGUAGES = ("fr", "es", "de", "pl", "pt", "it", "nl")

# Order the supplements are listed in, by kind
KINDS = ("kh", "ca", "mg", "trace", "nutrient", "food", "bundle", "brine", "other")

# Labels of the lists. A tuple is a noun that follows a number: (one, other),
# or (one, few, many) where the language needs three forms.
TEXTS: dict[str, dict[str, str | tuple[str, ...]]] = {
    "en": {
        "categories": "Equipment categories",
        "models": "Equipment models",
        "by_category_brand": "by category and brand",
        "tasks": "Maintenance tasks",
        "supplements": "Supplements",
        "brands": "brands",
        "by_kind_brand": "by kind and brand",
        "parameters": "Water parameters",
        "by_category": "by category",
        "water_tests": "Water tests",
        "by_parameter_brand": "by parameter and brand",
        "content": "Catalog content",
        "h.id": "Id",
        "h.task": "Task",
        "h.schedule": "Schedule",
        "h.icon": "Icon",
        "h.category": "Category",
        "h.scopes": "Scopes",
        "h.default_tasks": "Default tasks",
        "h.model": "Model",
        "h.power": "Power",
        "h.tasks": "Tasks",
        "h.supplement": "Supplement",
        "h.dose": "1 mL in 100 L",
        "h.symbol": "Symbol",
        "h.parameter": "Parameter",
        "h.unit": "Unit",
        "h.range": "Reef range",
        "h.test": "Test",
        "h.parameters": "Parameters",
        "yearly": "yearly",
        "day": "d",
        "salinity": "salinity",
        "unverified": "unverified",
        "target": "target",
        "unit.days": "days",
        "unit.weeks": "weeks",
        "unit.months": "months",
        "unit.years": "years",
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "trace elements",
        "kind.nutrient": "nutrients",
        "kind.food": "food",
        "kind.bundle": "bundle",
        "kind.brine": "brine",
        "kind.other": "other",
        "category.physical": "physical",
        "category.light": "light",
        "category.alkalinity": "alkalinity",
        "category.major": "major element",
        "category.minor": "minor element",
        "category.trace": "trace element",
        "category.nutrient": "nutrient",
        "method.titration": "titration",
        "method.direct": "direct",
    },
    "fr": {
        "categories": "Catégories d'équipement",
        "models": "Modèles d'équipement",
        "by_category_brand": "par catégorie et par marque",
        "tasks": "Tâches d'entretien",
        "supplements": "Suppléments",
        "brands": ("marque", "marques"),
        "by_kind_brand": "par type et par marque",
        "parameters": "Paramètres de l'eau",
        "by_category": "par catégorie",
        "water_tests": "Tests d'eau",
        "by_parameter_brand": "par paramètre et par marque",
        "content": "Contenu du catalogue",
        "h.id": "Id",
        "h.task": "Tâche",
        "h.schedule": "Périodicité",
        "h.icon": "Icône",
        "h.category": "Catégorie",
        "h.scopes": "Périmètres",
        "h.default_tasks": "Tâches par défaut",
        "h.model": "Modèle",
        "h.power": "Puissance",
        "h.tasks": "Tâches",
        "h.supplement": "Supplément",
        "h.dose": "1 mL dans 100 L",
        "h.symbol": "Symbole",
        "h.parameter": "Paramètre",
        "h.unit": "Unité",
        "h.range": "Plage récifale",
        "h.test": "Test",
        "h.parameters": "Paramètres",
        "yearly": "annuel",
        "day": "j",
        "salinity": "salinité",
        "unverified": "non vérifié",
        "target": "cible",
        "unit.days": ("jour", "jours"),
        "unit.weeks": ("semaine", "semaines"),
        "unit.months": "mois",
        "unit.years": ("an", "ans"),
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "oligo-éléments",
        "kind.nutrient": "nutriments",
        "kind.food": "nourriture",
        "kind.bundle": "lot",
        "kind.brine": "saumure",
        "kind.other": "autre",
        "category.physical": "physique",
        "category.light": "lumière",
        "category.alkalinity": "alcalinité",
        "category.major": "élément majeur",
        "category.minor": "élément mineur",
        "category.trace": "oligo-élément",
        "category.nutrient": "nutriment",
        "method.titration": "titrage",
        "method.direct": "lecture directe",
    },
    "es": {
        "categories": "Categorías de equipos",
        "models": "Modelos de equipos",
        "by_category_brand": "por categoría y marca",
        "tasks": "Tareas de mantenimiento",
        "supplements": "Suplementos",
        "brands": ("marca", "marcas"),
        "by_kind_brand": "por tipo y marca",
        "parameters": "Parámetros del agua",
        "by_category": "por categoría",
        "water_tests": "Tests de agua",
        "by_parameter_brand": "por parámetro y marca",
        "content": "Contenido del catálogo",
        "h.id": "Id",
        "h.task": "Tarea",
        "h.schedule": "Periodicidad",
        "h.icon": "Icono",
        "h.category": "Categoría",
        "h.scopes": "Ámbitos",
        "h.default_tasks": "Tareas por defecto",
        "h.model": "Modelo",
        "h.power": "Potencia",
        "h.tasks": "Tareas",
        "h.supplement": "Suplemento",
        "h.dose": "1 mL en 100 L",
        "h.symbol": "Símbolo",
        "h.parameter": "Parámetro",
        "h.unit": "Unidad",
        "h.range": "Rango de arrecife",
        "h.test": "Test",
        "h.parameters": "Parámetros",
        "yearly": "anual",
        "day": "d",
        "salinity": "salinidad",
        "unverified": "sin verificar",
        "target": "objetivo",
        "unit.days": ("día", "días"),
        "unit.weeks": ("semana", "semanas"),
        "unit.months": ("mes", "meses"),
        "unit.years": ("año", "años"),
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "oligoelementos",
        "kind.nutrient": "nutrientes",
        "kind.food": "alimento",
        "kind.bundle": "lote",
        "kind.brine": "salmuera",
        "kind.other": "otro",
        "category.physical": "físico",
        "category.light": "luz",
        "category.alkalinity": "alcalinidad",
        "category.major": "elemento mayor",
        "category.minor": "elemento menor",
        "category.trace": "oligoelemento",
        "category.nutrient": "nutriente",
        "method.titration": "valoración",
        "method.direct": "lectura directa",
    },
    "de": {
        "categories": "Gerätekategorien",
        "models": "Gerätemodelle",
        "by_category_brand": "nach Kategorie und Marke",
        "tasks": "Wartungsaufgaben",
        "supplements": "Supplemente",
        "brands": ("Marke", "Marken"),
        "by_kind_brand": "nach Art und Marke",
        "parameters": "Wasserparameter",
        "by_category": "nach Kategorie",
        "water_tests": "Wassertests",
        "by_parameter_brand": "nach Parameter und Marke",
        "content": "Kataloginhalt",
        "h.id": "ID",
        "h.task": "Aufgabe",
        "h.schedule": "Intervall",
        "h.icon": "Icon",
        "h.category": "Kategorie",
        "h.scopes": "Bereiche",
        "h.default_tasks": "Standardaufgaben",
        "h.model": "Modell",
        "h.power": "Leistung",
        "h.tasks": "Aufgaben",
        "h.supplement": "Supplement",
        "h.dose": "1 mL in 100 L",
        "h.symbol": "Symbol",
        "h.parameter": "Parameter",
        "h.unit": "Einheit",
        "h.range": "Riffbereich",
        "h.test": "Test",
        "h.parameters": "Parameter",
        "yearly": "jährlich",
        "day": "T",
        "salinity": "Salinität",
        "unverified": "ungeprüft",
        "target": "Zielwert",
        "unit.days": ("Tag", "Tage"),
        "unit.weeks": ("Woche", "Wochen"),
        "unit.months": ("Monat", "Monate"),
        "unit.years": ("Jahr", "Jahre"),
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "Spurenelemente",
        "kind.nutrient": "Nährstoffe",
        "kind.food": "Futter",
        "kind.bundle": "Set",
        "kind.brine": "Sole",
        "kind.other": "Sonstiges",
        "category.physical": "physikalisch",
        "category.light": "Licht",
        "category.alkalinity": "Alkalinität",
        "category.major": "Hauptelement",
        "category.minor": "Nebenelement",
        "category.trace": "Spurenelement",
        "category.nutrient": "Nährstoff",
        "method.titration": "Titration",
        "method.direct": "Direktablesung",
    },
    "pl": {
        "categories": "Kategorie sprzętu",
        "models": "Modele sprzętu",
        "by_category_brand": "według kategorii i marki",
        "tasks": "Zadania konserwacyjne",
        "supplements": "Suplementy",
        "brands": ("marka", "marki", "marek"),
        "by_kind_brand": "według rodzaju i marki",
        "parameters": "Parametry wody",
        "by_category": "według kategorii",
        "water_tests": "Testy wody",
        "by_parameter_brand": "według parametru i marki",
        "content": "Zawartość katalogu",
        "h.id": "Id",
        "h.task": "Zadanie",
        "h.schedule": "Harmonogram",
        "h.icon": "Ikona",
        "h.category": "Kategoria",
        "h.scopes": "Zakresy",
        "h.default_tasks": "Zadania domyślne",
        "h.model": "Model",
        "h.power": "Moc",
        "h.tasks": "Zadania",
        "h.supplement": "Suplement",
        "h.dose": "1 mL na 100 L",
        "h.symbol": "Symbol",
        "h.parameter": "Parametr",
        "h.unit": "Jednostka",
        "h.range": "Zakres rafowy",
        "h.test": "Test",
        "h.parameters": "Parametry",
        "yearly": "co roku",
        "day": "d",
        "salinity": "zasolenie",
        "unverified": "niezweryfikowane",
        "target": "cel",
        "unit.days": ("dzień", "dni", "dni"),
        "unit.weeks": ("tydzień", "tygodnie", "tygodni"),
        "unit.months": ("miesiąc", "miesiące", "miesięcy"),
        "unit.years": ("rok", "lata", "lat"),
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "pierwiastki śladowe",
        "kind.nutrient": "składniki odżywcze",
        "kind.food": "pokarm",
        "kind.bundle": "zestaw",
        "kind.brine": "solanka",
        "kind.other": "inne",
        "category.physical": "fizyczny",
        "category.light": "światło",
        "category.alkalinity": "zasadowość",
        "category.major": "pierwiastek główny",
        "category.minor": "pierwiastek poboczny",
        "category.trace": "pierwiastek śladowy",
        "category.nutrient": "składnik odżywczy",
        "method.titration": "miareczkowanie",
        "method.direct": "odczyt bezpośredni",
    },
    "pt": {
        "categories": "Categorias de equipamento",
        "models": "Modelos de equipamento",
        "by_category_brand": "por categoria e marca",
        "tasks": "Tarefas de manutenção",
        "supplements": "Suplementos",
        "brands": ("marca", "marcas"),
        "by_kind_brand": "por tipo e marca",
        "parameters": "Parâmetros da água",
        "by_category": "por categoria",
        "water_tests": "Testes de água",
        "by_parameter_brand": "por parâmetro e marca",
        "content": "Conteúdo do catálogo",
        "h.id": "Id",
        "h.task": "Tarefa",
        "h.schedule": "Periodicidade",
        "h.icon": "Ícone",
        "h.category": "Categoria",
        "h.scopes": "Âmbitos",
        "h.default_tasks": "Tarefas predefinidas",
        "h.model": "Modelo",
        "h.power": "Potência",
        "h.tasks": "Tarefas",
        "h.supplement": "Suplemento",
        "h.dose": "1 mL em 100 L",
        "h.symbol": "Símbolo",
        "h.parameter": "Parâmetro",
        "h.unit": "Unidade",
        "h.range": "Intervalo de recife",
        "h.test": "Teste",
        "h.parameters": "Parâmetros",
        "yearly": "anual",
        "day": "d",
        "salinity": "salinidade",
        "unverified": "não verificado",
        "target": "alvo",
        "unit.days": ("dia", "dias"),
        "unit.weeks": ("semana", "semanas"),
        "unit.months": ("mês", "meses"),
        "unit.years": ("ano", "anos"),
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "oligoelementos",
        "kind.nutrient": "nutrientes",
        "kind.food": "alimento",
        "kind.bundle": "conjunto",
        "kind.brine": "salmoura",
        "kind.other": "outro",
        "category.physical": "físico",
        "category.light": "luz",
        "category.alkalinity": "alcalinidade",
        "category.major": "elemento maior",
        "category.minor": "elemento menor",
        "category.trace": "oligoelemento",
        "category.nutrient": "nutriente",
        "method.titration": "titulação",
        "method.direct": "leitura direta",
    },
    "it": {
        "categories": "Categorie di attrezzature",
        "models": "Modelli di attrezzature",
        "by_category_brand": "per categoria e marca",
        "tasks": "Attività di manutenzione",
        "supplements": "Integratori",
        "brands": ("marca", "marche"),
        "by_kind_brand": "per tipo e marca",
        "parameters": "Parametri dell'acqua",
        "by_category": "per categoria",
        "water_tests": "Test dell'acqua",
        "by_parameter_brand": "per parametro e marca",
        "content": "Contenuto del catalogo",
        "h.id": "Id",
        "h.task": "Attività",
        "h.schedule": "Periodicità",
        "h.icon": "Icona",
        "h.category": "Categoria",
        "h.scopes": "Ambiti",
        "h.default_tasks": "Attività predefinite",
        "h.model": "Modello",
        "h.power": "Potenza",
        "h.tasks": "Attività",
        "h.supplement": "Integratore",
        "h.dose": "1 mL in 100 L",
        "h.symbol": "Simbolo",
        "h.parameter": "Parametro",
        "h.unit": "Unità",
        "h.range": "Intervallo reef",
        "h.test": "Test",
        "h.parameters": "Parametri",
        "yearly": "annuale",
        "day": "g",
        "salinity": "salinità",
        "unverified": "non verificato",
        "target": "obiettivo",
        "unit.days": ("giorno", "giorni"),
        "unit.weeks": ("settimana", "settimane"),
        "unit.months": ("mese", "mesi"),
        "unit.years": ("anno", "anni"),
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "oligoelementi",
        "kind.nutrient": "nutrienti",
        "kind.food": "cibo",
        "kind.bundle": "kit",
        "kind.brine": "salamoia",
        "kind.other": "altro",
        "category.physical": "fisico",
        "category.light": "luce",
        "category.alkalinity": "alcalinità",
        "category.major": "elemento maggiore",
        "category.minor": "elemento minore",
        "category.trace": "oligoelemento",
        "category.nutrient": "nutriente",
        "method.titration": "titolazione",
        "method.direct": "lettura diretta",
    },
    "nl": {
        "categories": "Apparatuurcategorieën",
        "models": "Apparatuurmodellen",
        "by_category_brand": "per categorie en merk",
        "tasks": "Onderhoudstaken",
        "supplements": "Supplementen",
        "brands": ("merk", "merken"),
        "by_kind_brand": "per soort en merk",
        "parameters": "Waterparameters",
        "by_category": "per categorie",
        "water_tests": "Watertests",
        "by_parameter_brand": "per parameter en merk",
        "content": "Inhoud van de catalogus",
        "h.id": "Id",
        "h.task": "Taak",
        "h.schedule": "Interval",
        "h.icon": "Pictogram",
        "h.category": "Categorie",
        "h.scopes": "Bereiken",
        "h.default_tasks": "Standaardtaken",
        "h.model": "Model",
        "h.power": "Vermogen",
        "h.tasks": "Taken",
        "h.supplement": "Supplement",
        "h.dose": "1 mL in 100 L",
        "h.symbol": "Symbool",
        "h.parameter": "Parameter",
        "h.unit": "Eenheid",
        "h.range": "Rifbereik",
        "h.test": "Test",
        "h.parameters": "Parameters",
        "yearly": "jaarlijks",
        "day": "d",
        "salinity": "saliniteit",
        "unverified": "niet geverifieerd",
        "target": "streefwaarde",
        "unit.days": ("dag", "dagen"),
        "unit.weeks": ("week", "weken"),
        "unit.months": ("maand", "maanden"),
        "unit.years": "jaar",
        "kind.kh": "KH",
        "kind.ca": "Ca",
        "kind.mg": "Mg",
        "kind.trace": "sporenelementen",
        "kind.nutrient": "nutriënten",
        "kind.food": "voer",
        "kind.bundle": "pakket",
        "kind.brine": "pekel",
        "kind.other": "overige",
        "category.physical": "fysisch",
        "category.light": "licht",
        "category.alkalinity": "alkaliniteit",
        "category.major": "hoofdelement",
        "category.minor": "nevenelement",
        "category.trace": "sporenelement",
        "category.nutrient": "nutriënt",
        "method.titration": "titratie",
        "method.direct": "directe aflezing",
    },
}


# Parameters as written on the test kits
PARAMETERS = {
    "kh": "KH",
    "ca": "Ca",
    "mg": "Mg",
    "k": "K",
    "sr": "Sr",
    "no3": "NO3",
    "po4": "PO4",
    "i": "I",
    "fe": "Fe",
}


def _t(lang: str, key: str, default: str | None = None) -> str | tuple[str, ...]:
    """A label in a language, else in English, else the default (the key)."""
    for table in (TEXTS.get(lang, {}), TEXTS["en"]):
        if key in table:
            return table[key]
    return key if default is None else default


def _s(lang: str, key: str, default: str | None = None) -> str:
    """A label that is a plain text (the plural form of a counted noun)."""
    text = _t(lang, key, default)
    return text if isinstance(text, str) else text[-1]


def _count(lang: str, value: object, key: str, default: str | None = None) -> str:
    """A number and its noun: "3 months", "1 mois", "2 lata", "5 lat"."""
    forms = _t(lang, key, default)
    if isinstance(forms, str):
        return f"{value} {forms}"
    if value == 1:
        return f"{value} {forms[0]}"
    if len(forms) == 3 and isinstance(value, int):
        few = value % 10 in (2, 3, 4) and value % 100 not in (12, 13, 14)
        return f"{value} {forms[1] if few else forms[2]}"
    return f"{value} {forms[-1]}"


def _cell(text: object) -> str:
    """Text safe in a markdown table cell."""
    return str(text).replace("|", "\\|").replace("\n", " ").strip()


def _details(summary: str, body: list[str]) -> list[str]:
    """A block that folds: closed by default, its summary always shown.

    Blank lines around the body keep the markdown (tables, nested blocks) working
    inside the HTML element, on GitHub as elsewhere.
    """
    return ["<details>", f"<summary>{summary}</summary>", "", *body, "", "</details>"]


def _table(header: list[str], rows: list[list[str]]) -> list[str]:
    """A markdown table; the cells are expected to be safe already."""
    return [
        "| " + " | ".join(header) + " |",
        "|" + "---|" * len(header),
        *("| " + " | ".join(row) + " |" for row in rows),
    ]


def _grouped(
    rows: list[tuple[str, str, str, list[str]]],
    header: list[str],
) -> list[str]:
    """Rows folded by type, then by brand: up to three levels with the list.

    @param rows: (type label, brand, sort key of the row, cells), in the order the
        types are listed in
    @param header: the columns of the table of a brand
    """
    lines: list[str] = []
    types = list(dict.fromkeys(kind for kind, _, _, _ in rows))
    for kind in types:
        of_type = [row for row in rows if row[0] == kind]
        brands = sorted({brand for _, brand, _, _ in of_type}, key=str.lower)
        body: list[str] = []
        for brand in brands:
            mine = sorted(
                (row for row in of_type if row[1] == brand), key=lambda r: r[2].lower()
            )
            body += _details(
                f"{_cell(brand)} ({len(mine)})",
                _table(header, [row[3] for row in mine]),
            )
            body.append("")
        lines += _details(f"<b>{_cell(kind)}</b> ({len(of_type)})", body[:-1])
        lines.append("")
    return lines[:-1]


def _name(data: dict, fallback: str, lang: str = "en") -> str:
    """Name of a translated descriptor in a language, else in English."""
    name = data.get("name")
    if isinstance(name, dict):
        return str(name.get(lang) or name.get("en") or fallback)
    return str(name or fallback)


def _visual(root: Path, folder: Path, prefix: str = "") -> str:
    """The thumbnail (else the image) of an entry folder, as an <img>.

    @param prefix: path from the README being written back to the root
    """
    for file in ("thumb.webp", "image.webp", "image.png"):
        path = folder / file
        if path.is_file():
            rel = path.relative_to(root).as_posix()
            return f'<img src="{prefix}{rel}" width="{THUMB_WIDTH}" alt="">'
    return ""


def _schedule(schedule: dict | None, lang: str = "en") -> str:
    """A schedule in a few words: "1 months (1-3)", "yearly, 03/01"."""
    if not isinstance(schedule, dict):
        return ""
    if schedule.get("type") == "interval":
        every = schedule.get("every", {})
        unit = schedule.get("unit", "")
        text = _count(lang, every.get("default"), f"unit.{unit}", unit)
        if "min" in every and "max" in every and every["min"] != every["max"]:
            text += f" ({every['min']}-{every['max']})"
        return text
    if schedule.get("type") == "seasonal":
        # Day/month, the order of every language of the ecosystem but en
        text = (
            f"{_s(lang, 'yearly')}, "
            f"{schedule.get('day', 1):02d}/{schedule.get('month', 1):02d}"
        )
        if "window_days" in schedule:
            text += f" (-{schedule['window_days']} {_s(lang, 'day')})"
        return text
    return str(schedule.get("type", ""))


def _folders(base: Path) -> list[Path]:
    if not base.is_dir():
        return []
    return [
        folder
        for folder in sorted(base.iterdir())
        if folder.is_dir() and not folder.name.startswith(".")
    ]


def _tasks(root: Path) -> dict[str, dict]:
    tasks_dir = root / "equipment" / "tasks"
    if not tasks_dir.is_dir():
        return {}
    return {path.stem: read_json(path) for path in sorted(tasks_dir.glob("*.json"))}


def _task_names(refs: list, tasks: dict[str, dict], lang: str = "en") -> str:
    names = []
    for ref in refs or []:
        task_id = ref.get("task", "") if isinstance(ref, dict) else str(ref)
        names.append(_name(tasks.get(task_id, {}), task_id, lang))
    return ", ".join(names)


def _header(lang: str, *keys: str) -> list[str]:
    """The columns of a table; an empty key is the column of the visuals."""
    return [_s(lang, f"h.{key}") if key else "" for key in keys]


def tasks_table(
    root: Path, tasks: dict[str, dict], lang: str = "en", prefix: str = ""
) -> list[str]:
    rows = [
        [
            f"`{task_id}`",
            _cell(_name(data, task_id, lang)),
            _cell(_schedule(data.get("schedule"), lang)),
            _cell(data.get("icon", "")),
        ]
        for task_id, data in tasks.items()
    ]
    return _details(
        f"<b>{_s(lang, 'tasks')}</b> ({len(tasks)})",
        _table(_header(lang, "id", "task", "schedule", "icon"), rows),
    )


def categories_table(
    root: Path, tasks: dict[str, dict], lang: str = "en", prefix: str = ""
) -> list[str]:
    folders = _folders(root / "equipment" / "categories")
    rows = []
    for folder in folders:
        data = read_json(folder / "category.json")
        rows.append(
            [
                _visual(root, folder, prefix),
                f"`{folder.name}`",
                _cell(_name(data, folder.name, lang)),
                _cell(", ".join(data.get("scopes", []))),
                _cell(_task_names(data.get("maintenance", []), tasks, lang)),
            ]
        )
    return _details(
        f"<b>{_s(lang, 'categories')}</b> ({len(folders)})",
        _table(_header(lang, "", "id", "category", "scopes", "default_tasks"), rows),
    )


def items_table(
    root: Path, tasks: dict[str, dict], lang: str = "en", prefix: str = ""
) -> list[str]:
    folders = _folders(root / "equipment" / "items")
    categories = root / "equipment" / "categories"
    rows: list[tuple[str, str, str, list[str]]] = []
    for folder in folders:
        data = read_json(folder / "item.json")
        category_id = str(data.get("category", ""))
        category_file = categories / category_id / "category.json"
        category = read_json(category_file) if category_file.is_file() else {}
        # Own visual, else the one of its category
        visual = _visual(root, folder, prefix) or _visual(
            root, categories / category_id, prefix
        )
        refs = list(data.get("maintenance", []))
        if data.get("inherit_maintenance", True):
            own = {r.get("task") for r in refs if isinstance(r, dict)}
            refs += [
                r
                for r in category.get("maintenance", [])
                if isinstance(r, dict) and r.get("task") not in own
            ]
        power = f"{data['power_w']} W" if "power_w" in data else ""
        model = str(data.get("model", ""))
        rows.append(
            (
                _name(category, category_id, lang),
                str(data.get("brand", "")),
                model,
                [visual, _cell(model), power, _cell(_task_names(refs, tasks, lang))],
            )
        )
    rows.sort(key=lambda r: r[0].lower())
    return _details(
        f"<b>{_s(lang, 'models')}</b> "
        f"({len(folders)}, {_s(lang, 'by_category_brand')})",
        _grouped(rows, _header(lang, "", "model", "power", "tasks")),
    )


def _effects(data: dict, lang: str = "en") -> str:
    if data.get("kind") == "brine" and "concentration_g_l" in data:
        concentration = data["concentration_g_l"]
        if isinstance(concentration, dict):
            concentration = concentration.get("default")
        return f"{_s(lang, 'salinity')} ({concentration} g/L)"
    parts = []
    for effect in data.get("effects", []):
        parameter = str(effect.get("parameter", ""))
        parts.append(
            f"+{effect.get('per_ml_per_100l')} {effect.get('unit', '')} "
            f"{PARAMETERS.get(parameter, parameter)}"
        )
    if not parts:
        return ""
    if data.get("verified"):
        return ", ".join(parts)
    return ", ".join(parts) + f" ({_s(lang, 'unverified')})"


UNITS = {
    "dkh": "dKH",
    "ppm": "ppm",
    "ppb": "ppb",
    "mg_l": "mg/L",
    "celsius": "°C",
    "fahrenheit": "°F",
    "mv": "mV",
    "ph": "pH",
    "sg": "SG",
    "ppt": "ppt",
    "umol_m2_s": "µmol/s·m²",
    "lux": "lx",
    "kelvin": "K",
}

# Order parameters are listed in, grouped by category.
PARAMETER_ORDER = (
    "physical",
    "light",
    "alkalinity",
    "major",
    "minor",
    "trace",
    "nutrient",
)


def _band(data: dict, lang: str = "en") -> str:
    """The reference band in a few words: "7-8.5 (8)"."""
    band = data.get("range")
    if not isinstance(band, dict):
        return ""
    low, high, optimal = band.get("low"), band.get("high"), band.get("optimal")
    if low is None and high is None:
        return f"{_s(lang, 'target')} {optimal}" if optimal is not None else ""
    text = f"{low}-{high}"
    if optimal is not None:
        text += f" ({optimal})"
    return text


def parameters_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    folders = _folders(root / "parameters" / "items")
    entries = [(folder, read_json(folder / "parameter.json")) for folder in folders]
    entries.sort(
        key=lambda e: (
            PARAMETER_ORDER.index(e[1]["category"])
            if e[1].get("category") in PARAMETER_ORDER
            else len(PARAMETER_ORDER),
            _name(e[1], e[0].name, lang).lower(),
        )
    )
    body: list[str] = []
    categories = list(dict.fromkeys(str(d.get("category", "")) for _, d in entries))
    for category in categories:
        mine = [(f, d) for f, d in entries if str(d.get("category", "")) == category]
        rows = [
            [
                _cell(data.get("symbol", "")),
                _cell(_name(data, folder.name, lang)),
                UNITS.get(str(data.get("unit", "")), str(data.get("unit", ""))),
                _cell(_band(data, lang)),
            ]
            for folder, data in mine
        ]
        body += _details(
            f"<b>{_s(lang, f'category.{category}', category)}</b> ({len(mine)})",
            _table(_header(lang, "symbol", "parameter", "unit", "range"), rows),
        )
        body.append("")
    return _details(
        f"<b>{_s(lang, 'parameters')}</b> ({len(entries)}, {_s(lang, 'by_category')})",
        body[:-1],
    )


def supplements_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    folders = _folders(root / "supplements" / "items")
    entries = [(folder, read_json(folder / "supplement.json")) for folder in folders]
    brands = {str(data.get("brand", "")) for _, data in entries}
    rows: list[tuple[str, str, str, list[str]]] = []
    for folder, data in entries:
        kind = str(data.get("kind", ""))
        name = _name(data, folder.name, lang)
        rows.append(
            (
                _s(lang, f"kind.{kind}", kind),
                str(data.get("brand", "")),
                name,
                [
                    _visual(root, folder, prefix),
                    _cell(name),
                    _cell(_effects(data, lang)),
                ],
            )
        )
    order = [_s(lang, f"kind.{kind}") for kind in KINDS]
    rows.sort(key=lambda r: order.index(r[0]) if r[0] in order else len(order))
    return _details(
        f"<b>{_s(lang, 'supplements')}</b> ({len(entries)}, "
        f"{_count(lang, len(brands), 'brands')}, {_s(lang, 'by_kind_brand')})",
        _grouped(rows, _header(lang, "", "supplement", "dose")),
    )


def _methods(data: dict, lang: str = "en") -> str:
    """The tests of a kit, e.g. 'KH (titration), NO3 (direct)'."""
    return ", ".join(
        f"{PARAMETERS.get(str(t.get('parameter')), t.get('parameter'))} "
        f"({_s(lang, f'method.{t.get("method")}', str(t.get('method')))})"
        for t in data.get("tests", [])
    )


def water_tests_table(root: Path, lang: str = "en", prefix: str = "") -> list[str]:
    folders = _folders(root / "water_tests" / "items")
    entries = [(folder, read_json(folder / "water_test.json")) for folder in folders]
    brands = {str(data.get("brand", "")) for _, data in entries}
    rows: list[tuple[str, str, str, list[str]]] = []
    for folder, data in entries:
        tests = data.get("tests") or [{}]
        parameter = str(tests[0].get("parameter", ""))
        name = _name(data, folder.name, lang)
        rows.append(
            (
                PARAMETERS.get(parameter, parameter),
                str(data.get("brand", "")),
                name,
                [
                    _visual(root, folder, prefix),
                    _cell(name),
                    _cell(_methods(data, lang)),
                ],
            )
        )
    order = list(PARAMETERS.values())
    rows.sort(key=lambda r: order.index(r[0]) if r[0] in order else len(order))
    return _details(
        f"<b>{_s(lang, 'water_tests')}</b> ({len(entries)}, "
        f"{_count(lang, len(brands), 'brands')}, {_s(lang, 'by_parameter_brand')})",
        _grouped(rows, _header(lang, "", "test", "parameters")),
    )


def render(root: Path, lang: str = "en", prefix: str = "") -> str:
    """The generated block, markers included.

    @param lang: language of the labels and of the names
    @param prefix: path from the README being written back to the root, put in
        front of the visuals
    """
    tasks = _tasks(root)
    blocks = [
        categories_table(root, tasks, lang, prefix),
        items_table(root, tasks, lang, prefix),
        tasks_table(root, tasks, lang, prefix),
        supplements_table(root, lang, prefix),
        parameters_table(root, lang, prefix),
        water_tests_table(root, lang, prefix),
    ]
    lines = [
        BEGIN,
        "<!-- Generated by scripts/readme_catalog.py: do not edit by hand -->",
        "",
    ]
    for block in blocks:
        lines += [*block, ""]
    lines.append(END)
    return "\n".join(lines)


def update(text: str, block: str, heading: str = "Catalog content") -> str:
    """The README with its generated block replaced (appended when missing).

    @param heading: title of the section created when the README has no markers
    @raise ValueError: markers out of order
    """
    start = text.find(BEGIN)
    end = text.find(END)
    if start == -1 and end == -1:
        return text.rstrip("\n") + f"\n\n## {heading}\n\n" + block + "\n"
    if start == -1 or end == -1 or end < start:
        raise ValueError(f"README markers {BEGIN} / {END} are broken")
    return text[:start] + block + text[end + len(END) :]


def targets(root: Path) -> list[tuple[Path, str, str]]:
    """Every README carrying the lists, as (file, language, path back to the root).

    README.md always; a translation only once its file exists.
    """
    out = [(root / "README.md", "en", "")]
    for lang in LANGUAGES:
        path = root / "doc" / lang / f"README.{lang}.md"
        if path.is_file():
            out.append((path, lang, "../../"))
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=(__doc__ or "").splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument(
        "--check", action="store_true", help="fail if a README is not up to date"
    )
    args = parser.parse_args(argv)
    status = 0
    for readme, lang, prefix in targets(args.root):
        label = readme.relative_to(args.root).as_posix()
        text = readme.read_text(encoding="utf-8")
        try:
            new = update(text, render(args.root, lang, prefix), _s(lang, "content"))
        except ValueError as err:
            print(f"{label}: {err}", file=sys.stderr)
            status = 1
            continue
        if new == text:
            print(f"{label} is up to date")
            continue
        if args.check:
            print(
                f"{label} is not up to date: run python scripts/readme_catalog.py",
                file=sys.stderr,
            )
            status = 1
            continue
        readme.write_text(new, encoding="utf-8")
        print(f"{label} updated")
    return status


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
