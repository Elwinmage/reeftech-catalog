"""Tests of scripts/readme_catalog.py: the lists of the README."""

from __future__ import annotations

import json
import sys
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "scripts"))

import readme_catalog as rc  # noqa: E402


def dump(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data), encoding="utf-8")


@pytest.fixture
def root(tmp_path: Path) -> Path:
    """A small catalog covering every kind of entry."""
    dump(
        tmp_path / "equipment/tasks/clean.json",
        {
            "name": {"en": "Clean", "fr": "Nettoyer"},
            "icon": "mdi:broom",
            "schedule": {
                "type": "interval",
                "unit": "months",
                "every": {"default": 3, "min": 1, "max": 6},
            },
        },
    )
    dump(
        tmp_path / "equipment/tasks/winter.json",
        {
            "name": {"en": "Winter"},
            "schedule": {"type": "seasonal", "month": 10, "day": 5, "window_days": 7},
        },
    )
    dump(
        tmp_path / "equipment/tasks/spring.json",
        {
            "name": {"en": "Spring"},
            "schedule": {"type": "seasonal", "month": 4, "day": 1},
        },
    )
    dump(
        tmp_path / "equipment/tasks/yearly.json",
        {
            "name": {"en": "Yearly"},
            "schedule": {
                "type": "interval",
                "unit": "years",
                "every": {"default": 1, "min": 1, "max": 1},
            },
        },
    )
    dump(
        tmp_path / "equipment/tasks/odd.json",
        {"name": "Odd", "schedule": {"type": "x"}},
    )
    dump(tmp_path / "equipment/tasks/bare.json", {"name": {"fr": "Nu"}})
    dump(
        tmp_path / "equipment/categories/heater/category.json",
        {
            "name": {"en": "Heater"},
            "scopes": ["aquarium", "pool"],
            "maintenance": [{"task": "clean"}, {"task": "yearly"}, "winter"],
        },
    )
    (tmp_path / "equipment/categories/heater/thumb.webp").write_bytes(b"x")
    (tmp_path / "equipment/categories/.hidden").mkdir(parents=True)
    dump(
        tmp_path / "equipment/items/eheim/item.json",
        {
            "category": "heater",
            "brand": "Eheim",
            "model": "200 | pro",
            "power_w": 200,
            "maintenance": [{"task": "clean"}, {"task": "gone"}],
        },
    )
    dump(
        tmp_path / "equipment/items/own/item.json",
        {
            "category": "missing",
            "brand": "Acme",
            "model": "X",
            "inherit_maintenance": False,
        },
    )
    (tmp_path / "equipment/items/own/image.png").write_bytes(b"x")
    dump(
        tmp_path / "supplements/items/kh/supplement.json",
        {
            "brand": "Red Sea",
            "name": "KH",
            "kind": "kh",
            "effects": [{"parameter": "kh", "unit": "dKH", "per_ml_per_100l": 0.1}],
            "verified": True,
        },
    )
    (tmp_path / "supplements/items/kh/image.webp").write_bytes(b"x")
    dump(
        tmp_path / "supplements/items/zinc/supplement.json",
        {
            "brand": "Acme",
            "name": "Zinc",
            "kind": "exotic",
            "effects": [{"parameter": "zn", "unit": "ppm", "per_ml_per_100l": 0.01}],
        },
    )
    dump(
        tmp_path / "supplements/items/brine/supplement.json",
        {"brand": "DIY", "name": "Brine", "kind": "brine", "concentration_g_l": 200},
    )
    dump(
        tmp_path / "supplements/items/food/supplement.json",
        {"brand": "Acme", "name": "Food", "kind": "food"},
    )
    dump(
        tmp_path / "water_tests/items/red-sea-kit/water_test.json",
        {
            "brand": "Red Sea",
            "name": "Kit",
            "tests": [
                {"parameter": "kh", "method": "titration"},
                {"parameter": "no3", "method": "direct"},
            ],
        },
    )
    (tmp_path / "water_tests/items/red-sea-kit/image.webp").write_bytes(b"x")
    (tmp_path / "README.md").write_text(
        "# Catalog\n\nIntro.\n\n" + rc.BEGIN + "\nold\n" + rc.END + "\n\n## End\n",
        encoding="utf-8",
    )
    return tmp_path


def test_render(root: Path) -> None:
    block = rc.render(root)
    assert block.startswith(rc.BEGIN) and block.endswith(rc.END)
    lines = block.splitlines()
    # Categories: visual, scopes and default tasks by name
    assert (
        '| <img src="equipment/categories/heater/thumb.webp" width="48" alt=""> '
        "| `heater` | Heater | aquarium, pool | Clean, Yearly, Winter |"
    ) in lines
    # Models: the category visual by default, own tasks then inherited ones
    assert (
        '| <img src="equipment/categories/heater/thumb.webp" width="48" alt=""> '
        "| 200 \\| pro | 200 W | Clean, gone, Yearly |"
    ) in lines
    assert (
        '| <img src="equipment/items/own/image.png" width="48" alt=""> | X |  |  |'
    ) in lines
    # Tasks and their schedules
    assert "| `clean` | Clean | 3 months (1-6) | mdi:broom |" in lines
    assert "| `yearly` | Yearly | 1 years |  |" in lines
    assert "| `winter` | Winter | yearly, 05/10 (-7 d) |  |" in lines
    assert "| `spring` | Spring | yearly, 01/04 |  |" in lines
    assert "| `odd` | Odd | x |  |" in lines
    assert "| `bare` | bare |  |  |" in lines
    # Supplements: folded by kind, then brand, then name
    assert (
        "<summary><b>Supplements</b> (4, 3 brands, by kind and brand)</summary>"
        in lines
    )
    assert "<summary>Acme (1)</summary>" in lines
    after = lines[
        lines.index(
            "<summary><b>Supplements</b> (4, 3 brands, by kind and brand)</summary>"
        ) :
    ]
    supplements = [
        line
        for line in after
        if "| Food |" in line or "| Zinc |" in line or "| Brine |" in line
    ]
    assert supplements == [
        "|  | Food |  |",
        "|  | Brine | salinity (200 g/L) |",
        "|  | Zinc | +0.01 ppm zn (unverified) |",
    ]
    assert (
        '| <img src="supplements/items/kh/image.webp" width="48" alt=""> '
        "| KH | +0.1 dKH KH |"
    ) in lines


def test_water_tests_render(root: Path) -> None:
    lines = rc.render(root).splitlines()
    assert (
        "<summary><b>Water tests</b> (1, 1 brands, by parameter and brand)</summary>"
    ) in lines
    assert (
        '| <img src="water_tests/items/red-sea-kit/image.webp" width="48" alt=""> '
        "| Kit | KH (titration), NO3 (direct) |"
    ) in lines


def test_parameters_render(tmp_path: Path) -> None:
    # A normal band, a target-only band, and no band at all.
    dump(
        tmp_path / "parameters/items/kh/parameter.json",
        {
            "name": {"en": "Alkalinity"},
            "symbol": "KH",
            "category": "alkalinity",
            "unit": "dkh",
            "range": {"low": 7, "high": 8.5, "optimal": 8},
        },
    )
    dump(
        tmp_path / "parameters/items/temp/parameter.json",
        {
            "name": {"en": "Temperature"},
            "symbol": "T",
            "category": "physical",
            "unit": "celsius",
            "range": {"optimal": 25.5},
        },
    )
    dump(
        tmp_path / "parameters/items/fe/parameter.json",
        {"name": {"en": "Iron"}, "symbol": "Fe", "category": "trace", "unit": "ppb"},
    )
    block = rc.render(tmp_path)
    lines = block.splitlines()
    title = "<summary><b>Water parameters</b> (3, by category)</summary>"
    assert title in lines
    # physical before alkalinity before trace, each with its band rendering
    after = lines[lines.index(title) :]
    rows = [
        line
        for line in after
        if line.startswith("| ") and not line.startswith("| Symbol")
    ]
    assert rows[0] == "| T | Temperature | °C | target 25.5 |"
    assert rows[1] == "| KH | Alkalinity | dKH | 7-8.5 (8) |"
    assert rows[2] == "| Fe | Iron | ppb |  |"


def test_schedule_without_one() -> None:
    assert rc._schedule(None) == ""


def test_empty_catalog(tmp_path: Path) -> None:
    block = rc.render(tmp_path)
    assert "<summary><b>Equipment categories</b> (0)</summary>" in block
    assert (
        "<summary><b>Supplements</b> (0, 0 brands, by kind and brand)</summary>"
        in block
    )


def test_update_markers() -> None:
    assert rc.update("a\n" + rc.BEGIN + "x" + rc.END + "\nb", "NEW") == "a\nNEW\nb"
    assert rc.update("# Title\n\n", "NEW") == "# Title\n\n## Catalog content\n\nNEW\n"
    for broken in (rc.BEGIN, rc.END, rc.END + rc.BEGIN):
        with pytest.raises(ValueError):
            rc.update(broken, "NEW")


def test_main_writes_then_checks(root: Path, capsys) -> None:
    assert rc.main(["--root", str(root), "--check"]) == 1
    assert "not up to date" in capsys.readouterr().err
    assert rc.main(["--root", str(root)]) == 0
    text = (root / "README.md").read_text(encoding="utf-8")
    assert text.startswith("# Catalog\n\nIntro.\n\n" + rc.BEGIN)
    assert text.endswith(rc.END + "\n\n## End\n")
    assert "README.md updated" in capsys.readouterr().out
    assert rc.main(["--root", str(root), "--check"]) == 0
    assert rc.main(["--root", str(root)]) == 0
    assert "up to date" in capsys.readouterr().out


def test_main_broken_markers(root: Path, capsys) -> None:
    (root / "README.md").write_text(rc.END + rc.BEGIN, encoding="utf-8")
    assert rc.main(["--root", str(root)]) == 1
    assert "broken" in capsys.readouterr().err


def test_every_list_is_folded_and_closed(root: Path) -> None:
    block = rc.render(root)
    assert block.count("<details>") == block.count("</details>")
    # Collapsed by default: no block is ever opened
    assert "<details open" not in block
    # The six lists are the top level
    tops = [
        line
        for line in block.splitlines()
        if line.startswith("<summary><b>") and "(" in line
    ]
    assert any("Equipment models" in line for line in tops)


def test_brine_concentration_range() -> None:
    # A concentration the user may set: its default is shown
    data = {"kind": "brine", "concentration_g_l": {"default": 250, "min": 100}}
    assert rc._effects(data) == "salinity (250 g/L)"


def test_every_language_has_every_label() -> None:
    english = rc.TEXTS["en"]
    assert set(rc.TEXTS) == {"en", *rc.LANGUAGES}
    for lang, table in rc.TEXTS.items():
        assert set(table) == set(english), lang
        # The supplements are sorted on the label of their kind
        kinds = [rc._s(lang, f"kind.{kind}") for kind in rc.KINDS]
        assert len(set(kinds)) == len(kinds), lang


def test_label_fallbacks() -> None:
    # An unknown language reads English; an unknown key gives its default, else itself
    assert rc._t("xx", "tasks") == "Maintenance tasks"
    assert rc._t("fr", "nope") == "nope"
    assert rc._t("fr", "kind.exotic", "exotic") == "exotic"
    # A counted noun read as plain text gives its plural
    assert rc._s("fr", "brands") == "marques"


def test_counted_nouns() -> None:
    # English keeps its single form, as the lists always had it
    assert rc._count("en", 1, "unit.years") == "1 years"
    assert rc._count("fr", 1, "unit.years") == "1 an"
    assert rc._count("fr", 3, "unit.years") == "3 ans"
    assert rc._count("fr", 3, "unit.months") == "3 mois"
    assert [rc._count("pl", n, "unit.years") for n in (1, 2, 5, 12, 22)] == [
        "1 rok",
        "2 lata",
        "5 lat",
        "12 lat",
        "22 lata",
    ]
    # No number to decline on: the last form
    assert rc._count("pl", None, "unit.years") == "None lat"
    assert rc._count("en", 2, "unit.fortnights", "fortnights") == "2 fortnights"


def test_render_in_french(root: Path) -> None:
    lines = rc.render(root, "fr", "../../").splitlines()
    # Names in French where the catalog has them, in English otherwise
    assert "| `clean` | Nettoyer | 3 mois (1-6) | mdi:broom |" in lines
    assert "| `yearly` | Yearly | 1 an |  |" in lines
    assert "| `winter` | Winter | annuel, 05/10 (-7 j) |  |" in lines
    assert "| `bare` | Nu |  |  |" in lines
    # Visuals reached from doc/fr/, labels of the columns translated
    assert "|  | Id | Catégorie | Périmètres | Tâches par défaut |" in lines
    assert (
        '| <img src="../../equipment/categories/heater/thumb.webp" width="48" alt=""> '
        "| `heater` | Heater | aquarium, pool | Nettoyer, Yearly, Winter |"
    ) in lines
    assert (
        '| <img src="../../equipment/items/own/image.png" width="48" alt=""> | X |  |  |'
    ) in lines
    assert (
        "<summary><b>Modèles d'équipement</b> (2, par catégorie et par marque)</summary>"
        in lines
    )
    title = (
        "<summary><b>Suppléments</b> (4, 3 marques, par type et par marque)</summary>"
    )
    assert title in lines
    after = lines[lines.index(title) :]
    supplements = [
        line
        for line in after
        if "| Food |" in line or "| Zinc |" in line or "| Brine |" in line
    ]
    # Same order as in English: it follows the kinds, not their labels
    assert supplements == [
        "|  | Food |  |",
        "|  | Brine | salinité (200 g/L) |",
        "|  | Zinc | +0.01 ppm zn (non vérifié) |",
    ]
    assert (
        "<summary><b>Tests d'eau</b> (1, 1 marque, par paramètre et par marque)</summary>"
    ) in lines
    assert (
        '| <img src="../../water_tests/items/red-sea-kit/image.webp" width="48" alt=""> '
        "| Kit | KH (titrage), NO3 (lecture directe) |"
    ) in lines


def test_parameters_in_french(tmp_path: Path) -> None:
    dump(
        tmp_path / "parameters/items/temp/parameter.json",
        {
            "name": {"en": "Temperature", "fr": "Température"},
            "symbol": "T",
            "category": "physical",
            "unit": "celsius",
            "range": {"optimal": 25.5},
        },
    )
    lines = rc.render(tmp_path, "fr").splitlines()
    assert "<summary><b>Paramètres de l'eau</b> (1, par catégorie)</summary>" in lines
    assert "<summary><b>physique</b> (1)</summary>" in lines
    assert "| Symbole | Paramètre | Unité | Plage récifale |" in lines
    assert "| T | Température | °C | cible 25.5 |" in lines


def test_main_refreshes_the_translations(root: Path, capsys) -> None:
    french = root / "doc/fr/README.fr.md"
    french.parent.mkdir(parents=True)
    french.write_text("# Catalogue\n", encoding="utf-8")
    assert [
        (path.relative_to(root).as_posix(), lang, prefix)
        for path, lang, prefix in rc.targets(root)
    ] == [("README.md", "en", ""), ("doc/fr/README.fr.md", "fr", "../../")]
    assert rc.main(["--root", str(root), "--check"]) == 1
    assert "doc/fr/README.fr.md is not up to date" in capsys.readouterr().err
    assert rc.main(["--root", str(root)]) == 0
    out = capsys.readouterr().out
    assert "README.md updated" in out and "doc/fr/README.fr.md updated" in out
    text = french.read_text(encoding="utf-8")
    # No markers yet: the section is created under its French title
    assert text.startswith("# Catalogue\n\n## Contenu du catalogue\n\n" + rc.BEGIN)
    assert "<b>Tâches d'entretien</b>" in text
    assert 'src="../../equipment/categories/heater/thumb.webp"' in text
    assert rc.main(["--root", str(root), "--check"]) == 0
    # One broken file does not hide the others
    french.write_text(rc.END + rc.BEGIN, encoding="utf-8")
    (root / "README.md").write_text("# Catalog\n", encoding="utf-8")
    assert rc.main(["--root", str(root)]) == 1
    captured = capsys.readouterr()
    assert "doc/fr/README.fr.md: " in captured.err and "broken" in captured.err
    assert "README.md updated" in captured.out
