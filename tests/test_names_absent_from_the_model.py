"""Checks of the report of the names PROTEA uses that the model does not record, on small fixtures."""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "names_absent_from_the_model.py"

#: PROTEA in miniature: a catalog of four operations (one without a literal name), a payload
#: with a payload base, a nested model, an alias and attributes that are not fields, an ORM
#: table, the weights kinds, and constants that declare keys and values or declare nothing.
PROTEA = {
    "protea/core/operation_catalog.py": """
        from dataclasses import replace

        from protea.core.operation_spec import OperationSpec
        from protea.core.operations.fit_thing import FitThingOperation, NamelessOperation
        from protea.core.operations.load_thing import LoadThingOperation, StoreThingOperation

        _JOB = OperationSpec(domain="universe")
        _REVIEWED = OperationSpec(domain="universe", status="review")

        CATALOG = (
            (LoadThingOperation, _JOB),
            (StoreThingOperation, _REVIEWED),
            (FitThingOperation, replace(_JOB, status="mirror")),
            (NamelessOperation, _JOB),
        )
    """,
    "protea/core/operations/load_thing.py": """
        from typing import ClassVar

        from protea_contracts import ProteaPayload
        from pydantic import BaseModel, Field


        class Window(BaseModel):
            window_role: str
            fitting_windows: list[str]


        class _ThingPayload(ProteaPayload, frozen=True):
            cut_release: int


        class LoadThingPayload(_ThingPayload, frozen=True):
            model_config = {"extra": "forbid"}
            photo_uri: str
            windows: list["Window"]
            batch: int = Field(default=5, alias="batch_size")
            LIMIT: ClassVar[int] = 3
            _seen: int = 0


        class LoadThingOperation:
            name = "load_cut_photo"


        class StoreThingOperation:
            name = "store_thing"
    """,
    "protea/core/operations/fit_thing.py": """
        NAME = "nameless"


        class FitThingOperation:
            name: str = "compare_paired_panels"


        class NamelessOperation:
            name = NAME
    """,
    "protea/infrastructure/orm/models/thing.py": """
        WEIGHT_KINDS = ("count_map", "reader")


        class Thing(Base):
            __tablename__ = "cut_photo"
            id: Mapped[int] = mapped_column(primary_key=True)
            photo_sha256: Mapped[str] = mapped_column(String(64))
            legacy = Column("old_name", String)
            members: Mapped[list["Member"]] = relationship()
    """,
    "protea/core/records.py": """
        from enum import StrEnum
        from typing import Literal

        STRATUM_KEYS: tuple[str, ...] = ("cell", "identity_band")
        _EXECUTION_META = {"scored_from": "a reason, which is prose"}
        VARIANT_COLUMNS = {"weighted": ("tp_w", "pred_w")}
        SHARED_FIELDS = frozenset({"tau_grid"})
        PIN_ROLES = ("donor-set",)
        WINDOW_KINDS = ["fitting", "selection"]
        NOT_DECLARED = ("ignored_name",)
        PROSE_KEYS = ("a sentence with spaces",)
        Rule = Literal["any_of", "all_of"]


        class Band(StrEnum):
            SHORT = "<=512"
            _ignore_ = "ignored"
    """,
}

#: Two of the account and job tables the report leaves out: a column only one of them maps
#: (operation), one both map (owner_id), and two an in-scope table maps too (id, photo_sha256).
ACCOUNTS = {
    "protea/infrastructure/orm/models/job.py": """
        class Job(Base):
            __tablename__ = "job"
            id: Mapped[int] = mapped_column(primary_key=True)
            operation: Mapped[str] = mapped_column(String)
            owner_id: Mapped[int] = mapped_column(ForeignKey("user.id"))


        class User(Base):
            __tablename__ = "user"
            id: Mapped[int] = mapped_column(primary_key=True)
            owner_id: Mapped[int] = mapped_column()
            photo_sha256: Mapped[str] = mapped_column(String(64))
    """,
}

#: The model in miniature: a label read in its code spelling, names recorded verbatim, a value,
#: a retired name, an event that holds an operation's name and a definition that mentions a key.
MODEL = """
    version: 9.9.9
    concepts:
    - id: cut_photo
      label_en: cut photo
      candidate_names: [cut photo]
      current_names:
      - where: PROTEA, accepted fields of load_thing
        names: [photo_uri, cut_photo_member]
    - id: stratum
      label_en: stratum
      canonical_name: stratum
      candidate_names: [stratum]
      values: [cell, "<=512"]
      current_names:
      - where: PROTEA
        names: [compare_paired_panels.method_axis]
      deprecated_names: [tau_grid]
      definition_en: A cell keyed by identity_band, with an id.
"""


@pytest.fixture(scope="module")
def script():
    spec = importlib.util.spec_from_file_location("names_absent_from_the_model", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


def write_tree(root: Path, files: dict[str, str]) -> Path:
    for path, text in files.items():
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(textwrap.dedent(text).lstrip(), encoding="utf-8")
    return root


@pytest.fixture
def protea(tmp_path: Path) -> Path:
    return write_tree(tmp_path / "PROTEA", PROTEA)


@pytest.fixture
def concepts(tmp_path: Path) -> Path:
    path = tmp_path / "concepts.yaml"
    path.write_text(textwrap.dedent(MODEL).lstrip(), encoding="utf-8")
    return path


def found(script, protea: Path, kind: str) -> set[tuple[str, str]]:
    uses, _ = script.names_in_protea(script.read_sources(protea, None))
    return {(use.name, use.where) for use in uses if use.kind == kind}


def reports(script, protea: Path, concepts: Path) -> dict:
    uses, _ = script.names_in_protea(script.read_sources(protea, None))
    return {r.kind: r for r in script.compare(uses, script.read_model(concepts))}


def test_operations_are_the_catalog_s_with_the_status_of_their_spec(script, protea: Path) -> None:
    assert found(script, protea, "operation") == {
        ("load_cut_photo", "protea/core/operations/load_thing.py"),
        ("store_thing", "protea/core/operations/load_thing.py (status review)"),
        ("compare_paired_panels", "protea/core/operations/fit_thing.py (status mirror)"),
    }
    _, notes = script.names_in_protea(script.read_sources(protea, None))
    assert notes == ["the catalog registers NamelessOperation, whose literal name is not found"]


def test_payload_fields_come_from_bases_and_nested_models_by_alias(script, protea: Path) -> None:
    here = "(protea/core/operations/load_thing.py)"
    assert found(script, protea, "payload field") == {
        ("cut_release", f"_ThingPayload {here}"),
        ("photo_uri", f"LoadThingPayload {here}"),
        ("windows", f"LoadThingPayload {here}"),
        ("batch_size", f"LoadThingPayload {here}"),
        ("window_role", f"Window, nested in LoadThingPayload.windows {here}"),
        ("fitting_windows", f"Window, nested in LoadThingPayload.windows {here}"),
    }


def test_tables_and_their_mapped_columns(script, protea: Path) -> None:
    here = "protea/infrastructure/orm/models/thing.py"
    assert found(script, protea, "table") == {("cut_photo", f"Thing ({here})")}
    assert found(script, protea, "column") == {
        ("id", "cut_photo"),
        ("photo_sha256", "cut_photo"),
        ("old_name", "cut_photo"),
    }


def test_weights_kinds_and_declared_constants(script, protea: Path) -> None:
    here = "protea/core/records.py"
    assert {name for name, _ in found(script, protea, "weights kind")} == {"count_map", "reader"}
    assert found(script, protea, "declared key") == {
        ("cell", f"{here}: STRATUM_KEYS"),
        ("identity_band", f"{here}: STRATUM_KEYS"),
        ("scored_from", f"{here}: _EXECUTION_META"),
        ("weighted", f"{here}: VARIANT_COLUMNS"),
        ("tp_w", f"{here}: VARIANT_COLUMNS"),
        ("pred_w", f"{here}: VARIANT_COLUMNS"),
        ("tau_grid", f"{here}: SHARED_FIELDS"),
    }
    assert found(script, protea, "declared value") == {
        ("donor-set", f"{here}: PIN_ROLES"),
        ("fitting", f"{here}: WINDOW_KINDS"),
        ("selection", f"{here}: WINDOW_KINDS"),
        ("any_of", f"{here}: Rule"),
        ("all_of", f"{here}: Rule"),
        ("<=512", f"{here}: Band"),
    }


def test_the_model_records_labels_in_code_spelling_and_other_names_verbatim(script, concepts: Path) -> None:
    model = script.read_model(concepts)
    for name in ("cut_photo", "cut photo", "photo_uri", "cell", "<=512", "compare_paired_panels.method_axis"):
        assert name in model.recorded, name
    assert "compare_paired_panels" not in model.recorded
    assert dict(model.retired) == {"tau_grid": {"stratum"}}


def test_names_split_into_recorded_retired_and_absent(script, protea: Path, concepts: Path) -> None:
    by_kind = reports(script, protea, concepts)
    assert set(by_kind) == set(script.KINDS)
    operation = by_kind["operation"]
    assert operation.recorded == set()
    assert set(operation.absent) == {"load_cut_photo", "store_thing", "compare_paired_panels"}
    assert operation.mentioned == {"compare_paired_panels": ["stratum"]}
    assert by_kind["table"].recorded == {"cut_photo"} and not by_kind["table"].absent
    assert by_kind["payload field"].recorded == {"photo_uri"}
    key = by_kind["declared key"]
    assert key.recorded == {"cell"}
    assert key.retired == {"tau_grid": ["stratum"]}
    assert "tau_grid" not in key.absent
    assert key.mentioned == {"identity_band": ["stratum"]}
    assert by_kind["declared value"].recorded == {"<=512"}


def test_a_plain_word_is_not_searched_in_the_model_s_prose(script, protea: Path, concepts: Path) -> None:
    column = reports(script, protea, concepts)["column"]
    assert set(column.absent) == {"id", "photo_sha256", "old_name"}
    assert column.mentioned == {}


def test_the_report_counts_and_lists_by_kind(script, protea: Path, concepts: Path) -> None:
    uses, notes = script.names_in_protea(script.read_sources(protea, None))
    model = script.read_model(concepts)
    by_kind = script.compare(uses, model)
    text = script.render(by_kind, notes, protea="PROTEA", model=model, concepts="concepts.yaml")
    assert "| operation | 3 | 0 | 0 | 0 | 3 | 1 |" in text
    assert "| declared key | 7 | 0 | 1 | 1 | 5 | 1 |" in text
    assert "## Operation: 3 absent of 3" in text
    where = "protea/core/operations/fit_thing.py (status mirror)"
    assert f"- `compare_paired_panels`: `{where}`. Mentioned on stratum" in text
    assert "- declared key `tau_grid`: retired on stratum" in text
    assert "## Weights kind: 2 absent of 2" in text
    assert "- the catalog registers NamelessOperation, whose literal name is not found" in text


def test_the_account_and_job_tables_and_the_columns_only_they_use_are_left_out(
    script, tmp_path: Path, concepts: Path
) -> None:
    protea = write_tree(tmp_path / "PROTEA", {**PROTEA, **ACCOUNTS})
    by_kind = reports(script, protea, concepts)
    table, column = by_kind["table"], by_kind["column"]
    assert table.left_out == {"job", "user"}
    assert set(table.places) == {"cut_photo"}
    assert column.left_out == {"operation", "owner_id"}
    assert column.places["id"] == ["cut_photo"]
    assert column.places["photo_sha256"] == ["cut_photo"]
    assert all(not r.left_out for kind, r in by_kind.items() if kind not in {"table", "column"})


def test_the_report_says_how_many_names_it_leaves_out_and_why(
    script, tmp_path: Path, concepts: Path
) -> None:
    protea = write_tree(tmp_path / "PROTEA", {**PROTEA, **ACCOUNTS})
    uses, notes = script.names_in_protea(script.read_sources(protea, None))
    model = script.read_model(concepts)
    text = script.render(script.compare(uses, model), notes, protea="PROTEA", model=model, concepts="c")
    assert "| table | 3 | 2 | 1 | 0 | 0 | 0 |" in text
    assert "| column | 5 | 2 | 0 | 0 | 3 | 0 |" in text
    assert "## Out of scope: 4 names" in text
    assert script.OUT_OF_SCOPE_REASON in text
    assert "- Tables, 2: `job`, `user`" in text
    assert "- Columns only they use: 2" in text
    assert "- Listed as out of scope, and not declared by PROTEA: `anon_quota`, `api_key`," in text
    assert "## Table: 0 absent of 1, and 2 out of scope" in text
    assert "## Column: 3 absent of 3, and 2 out of scope" in text
    assert "`operation`" not in text and "`owner_id`" not in text
    assert "- `photo_sha256`: `cut_photo`\n" in text


def test_the_script_exits_0_whatever_it_finds(script, protea: Path, concepts: Path, capsys) -> None:
    assert script.main(["--protea", str(protea), "--concepts", str(concepts)]) == 0
    out = capsys.readouterr().out
    assert out.startswith("# Names PROTEA uses that the semantic model does not record")
    assert "version 9.9.9" in out


def test_an_input_it_cannot_read_is_an_error(script, tmp_path: Path, concepts: Path) -> None:
    with pytest.raises(SystemExit) as stopped:
        script.main(["--protea", str(tmp_path / "missing"), "--concepts", str(concepts)])
    assert stopped.value.code not in (0, None)


@pytest.mark.skipif(shutil.which("git") is None, reason="needs git")
def test_a_revision_is_read_through_git_not_from_the_files_on_disk(script, protea: Path) -> None:
    def git(*arguments: str) -> None:
        subprocess.run(
            ["git", "-c", "user.name=test", "-c", "user.email=test@example.invalid",
             "-c", "commit.gpgsign=false", *arguments],
            cwd=protea, check=True, capture_output=True,
        )

    git("init", "-q")
    git("add", "-A")
    git("commit", "-q", "-m", "fixture")
    module = protea / "protea/core/operations/load_thing.py"
    module.write_text(module.read_text().replace('"load_cut_photo"', '"load_other"'), encoding="utf-8")

    def operations(ref: str | None) -> set[str]:
        uses, _ = script.names_in_protea(script.read_sources(protea, ref))
        return {use.name for use in uses if use.kind == "operation"}

    assert "load_cut_photo" in operations("HEAD")
    assert "load_other" in operations(None)
    with pytest.raises(SystemExit):
        script.read_sources(protea, "no-such-revision")
