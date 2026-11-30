"""Report the names PROTEA uses that the semantic model does not record.

PROTEA's ADR-D67, decision 16: every new canonical name (operations, tables, columns, payload
and record keys, weights kinds, meta keys, feature families, record vocabularies) is accepted by
the author and recorded in this model before the code that carries it merges. This script reads
one revision of PROTEA and this model's concepts and prints, kind by kind, every name the code
declares that the model does not record, with counts.

IT IS A REPORT, NOT A GATE. It exits 0 whatever it finds, and non-zero only when it cannot read
its inputs. A name it lists is not wrong because it is listed: many predate the model, and the
author decides which become a card's names.

WHAT IT READS FROM PROTEA. The code, parsed and never imported, so it needs neither PROTEA's
dependencies nor a database; with ``--ref`` it reads a revision through git, with no checkout.
Classes are found by their name, wherever they are defined.

- operation: the name of every operation the catalog registers
  (``protea/core/operation_catalog.py``), read from its class's ``name``;
- payload field: the fields of every payload schema (a subclass of ``ProteaPayload``, directly
  or through another payload class) and of the models its fields nest, by their alias when they
  declare one;
- weights kind: the members of ``WEIGHT_KINDS``;
- table and column: every ORM class's ``__tablename__`` and the attributes it maps to columns;
- declared key: the strings of every module-level constant whose name ends in ``_KEYS``,
  ``_COLUMNS``, ``_COLS``, ``_FIELDS``, ``_SUBFIELDS`` or ``_META`` (a tuple, list or set of
  strings; of a dict, its keys and the strings of its tuple values): the record keys, artifact
  columns, fields and meta keys the code declares in one place;
- declared value: the same for constants whose name ends in ``_KINDS`` or ``_ROLES``, the values
  of every string enumeration and the members of every module-level ``Literal`` alias: the
  kinds, roles and states the code's records take.

WHAT IT DOES NOT READ YET: the API's request and response models, the vocabularies that
protea-contracts owns (the feature families among them), job events, refusal codes, and the
values a payload field's own ``Literal`` annotation allows.

WHAT IT LEAVES OUT. The platform's account and job tables (``OUT_OF_SCOPE_TABLES``: its users,
their sessions, keys, tokens, quotas and audit, the anonymous quotas, the visitors' events, the
support entries, and the jobs with their events and comments) and the columns only they use: the
author decided on 2026-11-30 that they stay out of the model. A column another table also uses is
still read, from that table alone. The report counts what it leaves out and says why.

WHAT THE MODEL RECORDS. Every card's identifier, English label, canonical name, candidate
names, current names, values and examples, and apart from them its retired names. A label is
also read in its code spelling (``cut photo`` records ``cut_photo``); every other name only
verbatim. A name counts as recorded when the model holds the same spelling on any card, whatever
kind of name it is there: the report does not ask whether it is recorded as the same kind.

WHAT IT PRINTS. For each kind, how many distinct names PROTEA uses, how many it leaves out, how
many the model records, how many it retired and PROTEA still uses, and every absent one (neither
recorded nor retired) with where PROTEA declares it. An absent code spelling (one with an
underscore, a dot or a hyphen) that the model mentions without recording it, inside a longer
recorded name (an event such as ``compare_paired_panels.method_axis``), in a where label or in a
definition, names the cards that mention it; a plain word such as ``score`` is not searched,
since prose holds it everywhere. The retired names PROTEA still uses are listed apart, because a
retired spelling is one the code was meant to drop.

Usage:
  uv run python scripts/names_absent_from_the_model.py --protea ../PROTEA
  uv run python scripts/names_absent_from_the_model.py --protea ../PROTEA --ref origin/develop
"""

from __future__ import annotations

import argparse
import ast
import io
import re
import subprocess
import sys
import tarfile
from collections import defaultdict
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONCEPTS = ROOT / "data" / "concepts.yaml"

#: Where PROTEA's code lives in its repository, and the file whose catalog registers operations.
PACKAGE = "protea"
CATALOG = "protea/core/operation_catalog.py"

#: The base of every payload schema, and the bases of the models a payload's fields nest.
PAYLOAD_BASE = "ProteaPayload"
MODEL_BASES = frozenset({"BaseModel", PAYLOAD_BASE})
#: A payload class's attributes that are configuration, not fields.
NOT_FIELDS = frozenset({"model_config"})

#: The calls that map an ORM class's attribute to a column.
COLUMN_CALLS = frozenset({"mapped_column", "Column"})

#: The tables the report leaves out, with the columns only they use: the platform's accounts and
#: jobs, which the author decided on 2026-11-30 stay out of the model.
OUT_OF_SCOPE_TABLES = frozenset({
    "anon_quota",
    "api_key",
    "auth_audit",
    "email_token",
    "user",
    "user_quota",
    "user_session",
    "visitor_event",
    "support_entry",
    "job",
    "job_comment",
    "job_event",
})
#: Why they are left out, as the report says it.
OUT_OF_SCOPE_REASON = (
    "The account and job tables stay out of the model, as the author decided on 2026-11-30: "
    "the users, their sessions, keys, tokens, quotas and audit, the anonymous quotas, the "
    "visitors' events, the support entries, and the jobs with their events and comments."
)

#: The constant that lists the kinds of weights.
WEIGHT_KINDS = "WEIGHT_KINDS"

#: Module-level constants that declare names, by the last word of the constant's name.
DECLARED_KEYS = re.compile(r"^_?(?:[A-Z0-9]+_)*(?:KEYS|COLUMNS|COLS|FIELDS|SUBFIELDS|META)$")
DECLARED_VALUES = re.compile(r"^_?(?:[A-Z0-9]+_)*(?:KINDS|ROLES)$")
#: The bases that make a class a string enumeration.
ENUM_BASES = frozenset({"Enum", "StrEnum"})

#: The kinds of name, in the order the report prints them.
KINDS = (
    "operation",
    "payload field",
    "weights kind",
    "table",
    "column",
    "declared key",
    "declared value",
)

#: A name has no whitespace; a string with some is prose, not a name.
NAME = re.compile(r"^\S+$")
#: A code spelling: a name with an underscore, a dot or a hyphen, searched for in the model's prose.
CODE_SPELLING = re.compile(r"[_.\-]")

#: A card's prose, searched for the mentions of absent code spellings.
PROSE = ("definition_en", "naming_conflict", "review_note", "external_match")

#: How many places the report names for one name before it counts the rest.
PLACES_SHOWN = 4


@dataclass(frozen=True, order=True)
class Use:
    """One name PROTEA's code declares: its kind, its spelling and where it is declared."""

    kind: str
    name: str
    where: str


# Reading PROTEA ---------------------------------------------------------------------------------


def read_sources(protea: Path, ref: str | None) -> dict[str, str]:
    """PROTEA's Python files under ``protea/`` by path: on disk, or at ``ref`` through git."""
    if ref is None:
        package = protea / PACKAGE
        if not package.is_dir():
            raise SystemExit(f"{package} is not a directory: --protea names a PROTEA checkout")
        return {
            path.relative_to(protea).as_posix(): path.read_text(encoding="utf-8")
            for path in sorted(package.rglob("*.py"))
        }
    done = subprocess.run(
        ["git", "-C", str(protea), "archive", "--format=tar", ref, PACKAGE],
        capture_output=True,
        check=False,
    )
    if done.returncode != 0:
        raise SystemExit(f"git archive {ref} failed: {done.stderr.decode(errors='replace').strip()}")
    sources = {}
    with tarfile.open(fileobj=io.BytesIO(done.stdout)) as archive:
        for member in archive.getmembers():
            if member.isfile() and member.name.endswith(".py"):
                sources[member.name] = archive.extractfile(member).read().decode("utf-8")
    return sources


def describe_revision(protea: Path, ref: str | None) -> str:
    """What was read: the revision and its commit, or the files on disk."""
    done = subprocess.run(
        ["git", "-C", str(protea), "rev-parse", "--short=8", f"{ref or 'HEAD'}^{{commit}}"],
        capture_output=True,
        text=True,
        check=False,
    )
    commit = done.stdout.strip() if done.returncode == 0 else ""
    if ref is not None:
        return f"`{ref}` ({commit}) of {protea.resolve().name}"
    tail = f", whose HEAD is {commit}, with any uncommitted changes" if commit else ""
    return f"the files on disk of {protea.resolve().name}{tail}"


@dataclass(frozen=True)
class Class:
    """A class defined at the top of a module."""

    path: str
    node: ast.ClassDef

    @property
    def name(self) -> str:
        return self.node.name

    @property
    def bases(self) -> frozenset[str]:
        return frozenset(filter(None, (simple_name(base) for base in self.node.bases)))


def simple_name(node: ast.expr) -> str:
    """The last identifier of ``a``, ``a.b`` or ``a[T]``; empty for anything else."""
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, ast.Subscript):
        return simple_name(node.value)
    return ""


def parse(sources: Mapping[str, str]) -> tuple[dict[str, ast.Module], list[str]]:
    """Every module's tree, and a note for each file that does not parse."""
    modules, notes = {}, []
    for path, text in sorted(sources.items()):
        try:
            modules[path] = ast.parse(text, filename=path)
        except SyntaxError as error:
            where = f"{path}, line {error.lineno}"
            notes.append(f"{where} does not parse ({error.msg}), so the file's names are not read")
    return modules, notes


def class_index(modules: Mapping[str, ast.Module]) -> dict[str, list[Class]]:
    """Every top-level class by its name; a name defined in several modules keeps them all."""
    index: dict[str, list[Class]] = defaultdict(list)
    for path, module in modules.items():
        for node in module.body:
            if isinstance(node, ast.ClassDef):
                index[node.name].append(Class(path, node))
    return index


def derived_from(index: Mapping[str, list[Class]], roots: Iterable[str]) -> set[str]:
    """The names of the classes that derive from one of ``roots``, directly or through each other."""
    found: set[str] = set()
    bases = set(roots)
    changed = True
    while changed:
        changed = False
        for name, classes in index.items():
            if name not in found and any(c.bases & bases for c in classes):
                found.add(name)
                bases.add(name)
                changed = True
    return found


def assigned(statement: ast.stmt) -> Iterator[tuple[str, ast.expr | None, ast.expr | None]]:
    """``(name, annotation, value)`` for each plain name a statement binds."""
    if isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name):
        yield statement.target.id, statement.annotation, statement.value
    elif isinstance(statement, ast.Assign):
        for target in statement.targets:
            if isinstance(target, ast.Name):
                yield target.id, None, statement.value


def string_value(node: ast.expr | None) -> str | None:
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else None


def call_name(node: ast.expr | None) -> str:
    return simple_name(node.func) if isinstance(node, ast.Call) else ""


def declared_strings(node: ast.expr | None) -> list[str]:
    """The names a constant declares: a tuple's, list's or set's strings, or a dict's keys and
    the strings of its tuple values. Prose (a string with a space) is not a name."""
    if node is None:
        return []
    if isinstance(node, ast.Call) and call_name(node) in {"frozenset", "set", "tuple", "list"}:
        return declared_strings(node.args[0]) if node.args else []
    if isinstance(node, (ast.Tuple, ast.List, ast.Set)):
        found = [string_value(element) for element in node.elts]
    elif isinstance(node, ast.Dict):
        found = [string_value(key) for key in node.keys if key is not None]
        for value in node.values:
            if isinstance(value, (ast.Tuple, ast.List, ast.Set)):
                found += declared_strings(value)
    else:
        return []
    return [text for text in found if text and NAME.match(text)]


def literal_members(node: ast.expr | None) -> list[str]:
    """The strings of ``Literal["a", "b"]``; empty for anything else."""
    if not (isinstance(node, ast.Subscript) and simple_name(node.value) == "Literal"):
        return []
    elements = node.slice.elts if isinstance(node.slice, ast.Tuple) else [node.slice]
    return [text for text in map(string_value, elements) if text and NAME.match(text)]


# The kinds of name ------------------------------------------------------------------------------


def catalog_rows(module: ast.Module) -> list[tuple[str, str | None]]:
    """The operation classes the catalog registers, each with the status its spec declares."""
    imported = {
        alias.asname or alias.name
        for node in module.body
        if isinstance(node, ast.ImportFrom)
        for alias in node.names
    }
    specs = {
        name: value for node in module.body for name, _, value in assigned(node) if value is not None
    }
    rows = []
    for node in ast.walk(module):
        if (
            isinstance(node, ast.Tuple)
            and len(node.elts) == 2
            and isinstance(node.elts[0], ast.Name)
            and node.elts[0].id in imported
            and node.elts[0].id.endswith("Operation")
        ):
            rows.append((node.elts[0].id, spec_status(node.elts[1], specs)))
    return sorted(set(rows), key=lambda row: (row[0], row[1] or ""))


def spec_status(node: ast.expr, specs: Mapping[str, ast.expr], depth: int = 0) -> str | None:
    """The ``status`` a spec sets, itself or through the module-level spec it is built from."""
    for child in ast.walk(node):
        if isinstance(child, ast.keyword) and child.arg == "status" and string_value(child.value):
            return string_value(child.value)
    if depth < 5:
        for child in ast.walk(node):
            if isinstance(child, ast.Name) and child.id in specs:
                status = spec_status(specs[child.id], specs, depth + 1)
                if status:
                    return status
    return None


def class_name_attribute(cls: Class) -> str | None:
    """The literal ``name`` a class body sets, or None."""
    for statement in cls.node.body:
        for name, _, value in assigned(statement):
            if name == "name" and string_value(value):
                return string_value(value)
    return None


def operations(
    modules: Mapping[str, ast.Module], index: Mapping[str, list[Class]]
) -> tuple[list[Use], list[str]]:
    """The name of every operation the catalog registers."""
    if CATALOG not in modules:
        return [], [f"{CATALOG} is missing, so no operation is read"]
    uses, notes = [], []
    rows = catalog_rows(modules[CATALOG])
    if not rows:
        notes.append(f"{CATALOG} registers no operation this script can read")
    for class_name, status in rows:
        named = [(cls, class_name_attribute(cls)) for cls in index.get(class_name, [])]
        named = [(cls, name) for cls, name in named if name]
        if not named:
            notes.append(f"the catalog registers {class_name}, whose literal name is not found")
        for cls, name in named:
            where = cls.path + (f" (status {status})" if status else "")
            uses.append(Use("operation", name, where))
    return uses, notes


def annotation_names(node: ast.expr | None) -> set[str]:
    """The identifiers an annotation names, quoted ones included."""
    names: set[str] = set()
    for child in ast.walk(node) if node is not None else ():
        if isinstance(child, ast.Name):
            names.add(child.id)
        elif isinstance(child, ast.Attribute):
            names.add(child.attr)
        elif isinstance(child, ast.Constant) and isinstance(child.value, str):
            try:
                names |= annotation_names(ast.parse(child.value, mode="eval").body)
            except SyntaxError:
                pass
    return names


def field_alias(value: ast.expr | None) -> str | None:
    """The alias ``Field(alias=...)`` gives a field, or None."""
    if call_name(value) != "Field":
        return None
    for keyword in value.keywords:
        if keyword.arg in {"alias", "validation_alias"} and string_value(keyword.value):
            return string_value(keyword.value)
    return None


def model_fields(cls: Class) -> Iterator[tuple[str, set[str]]]:
    """Each field a model class declares, by its alias when it has one, with the identifiers
    its annotation names."""
    for statement in cls.node.body:
        if not (isinstance(statement, ast.AnnAssign) and isinstance(statement.target, ast.Name)):
            continue
        name = statement.target.id
        named = annotation_names(statement.annotation)
        if name.startswith("_") or name in NOT_FIELDS or "ClassVar" in named:
            continue
        yield field_alias(statement.value) or name, named


def payload_fields(index: Mapping[str, list[Class]]) -> list[Use]:
    """The fields of every payload schema and of every model a payload's field nests."""
    payloads = derived_from(index, {PAYLOAD_BASE})
    models = derived_from(index, MODEL_BASES)
    queue = [(cls, cls.name) for name in sorted(payloads) for cls in index[name]]
    seen = {(cls.path, cls.name) for cls, _ in queue}
    uses = []
    while queue:
        cls, label = queue.pop(0)
        for name, named in model_fields(cls):
            uses.append(Use("payload field", name, f"{label} ({cls.path})"))
            for nested in sorted(named & models):
                candidates = index[nested]
                same_module = [c for c in candidates if c.path == cls.path]
                for target in same_module or candidates:
                    if (target.path, target.name) not in seen:
                        seen.add((target.path, target.name))
                        queue.append((target, f"{target.name}, nested in {cls.name}.{name}"))
    return uses


def tables_and_columns(index: Mapping[str, list[Class]]) -> list[Use]:
    """Every ORM table and the columns its class maps."""
    uses = []
    for classes in index.values():
        for cls in classes:
            table = None
            for statement in cls.node.body:
                for name, _, value in assigned(statement):
                    if name == "__tablename__" and string_value(value):
                        table = string_value(value)
            if table is None:
                continue
            uses.append(Use("table", table, f"{cls.name} ({cls.path})"))
            for statement in cls.node.body:
                for name, _, value in assigned(statement):
                    if call_name(value) in COLUMN_CALLS:
                        explicit = string_value(value.args[0]) if value.args else None
                        uses.append(Use("column", explicit or name, table))
    return uses


def enum_values(path: str, node: ast.ClassDef) -> list[Use]:
    """The values of a string enumeration; nothing for any other class."""
    if not {simple_name(base) for base in node.bases} & ENUM_BASES:
        return []
    return [
        Use("declared value", text, f"{path}: {node.name}")
        for statement in node.body
        for name, _, value in assigned(statement)
        if (text := string_value(value)) and not name.startswith("_") and NAME.match(text)
    ]


def constants(modules: Mapping[str, ast.Module]) -> list[Use]:
    """The weights kinds, the declared keys and the declared values of every module."""
    uses = []
    for path, module in modules.items():
        for statement in module.body:
            if isinstance(statement, ast.ClassDef):
                uses += enum_values(path, statement)
            for name, _, value in assigned(statement):
                if name == WEIGHT_KINDS:
                    kind, members = "weights kind", declared_strings(value)
                elif DECLARED_KEYS.match(name):
                    kind, members = "declared key", declared_strings(value)
                elif DECLARED_VALUES.match(name):
                    kind, members = "declared value", declared_strings(value)
                else:
                    kind, members = "declared value", literal_members(value)
                uses += [Use(kind, text, f"{path}: {name}") for text in members]
    return uses


def names_in_protea(sources: Mapping[str, str]) -> tuple[list[Use], list[str]]:
    """Every name of every kind PROTEA's code declares, and notes on what could not be read."""
    modules, notes = parse(sources)
    index = class_index(modules)
    found, catalog_notes = operations(modules, index)
    found += payload_fields(index) + tables_and_columns(index) + constants(modules)
    return sorted(set(found)), notes + catalog_notes


# Reading the model ------------------------------------------------------------------------------


def code_spelling(label: str) -> str:
    """A label as code spells it: lower case, spaces and hyphens as underscores."""
    return re.sub(r"[\s\-]+", "_", label.strip()).lower()


@dataclass
class Model:
    """The names the model records and retires, and the texts that mention names."""

    version: str
    recorded: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    retired: dict[str, set[str]] = field(default_factory=lambda: defaultdict(set))
    #: Each card's names, where labels, definitions and notes, one per line, for the mentions.
    texts: dict[str, str] = field(default_factory=dict)

    def mentions(self, name: str) -> list[str]:
        """The cards whose texts hold ``name`` as a whole token; empty for a plain word."""
        if not CODE_SPELLING.search(name):
            return []
        token = re.compile(rf"(?<![A-Za-z0-9_]){re.escape(name)}(?![A-Za-z0-9_])")
        return sorted(card for card, text in self.texts.items() if token.search(text))


def read_model(concepts: Path) -> Model:
    """The model's recorded and retired names, read from its concepts."""
    try:
        data = yaml.safe_load(concepts.read_text(encoding="utf-8"))
    except OSError as error:
        raise SystemExit(f"cannot read the model's concepts: {error}") from error
    model = Model(version=str(data.get("version", "")))
    for card in data.get("concepts", []):
        card_id = card["id"]
        labels = [
            card_id,
            card.get("label_en", ""),
            card.get("canonical_name") or "",
            *card.get("candidate_names", []),
        ]
        verbatim = [
            *(name for use in card.get("current_names", []) for name in use.get("names", [])),
            *(card.get("values") or []),
            *(card.get("examples") or []),
        ]
        for text in filter(None, labels):
            model.recorded[text].add(card_id)
            model.recorded[code_spelling(text)].add(card_id)
        for text in verbatim:
            model.recorded[str(text)].add(card_id)
        for text in card.get("deprecated_names") or []:
            model.retired[str(text)].add(card_id)
        prose = [card.get(key) or "" for key in PROSE]
        wheres = [use.get("where", "") for use in card.get("current_names", [])]
        retired = card.get("deprecated_names") or []
        texts = (*verbatim, *retired, *wheres, *prose)
        model.texts[card_id] = "\n".join(str(text) for text in texts if text)
    return model


# The report -------------------------------------------------------------------------------------


@dataclass
class KindReport:
    """One kind of name: what PROTEA uses, what the model records, retires and lacks, and what
    the report leaves out."""

    kind: str
    places: dict[str, list[str]]
    recorded: set[str]
    retired: dict[str, list[str]]
    absent: dict[str, list[str]]
    mentioned: dict[str, list[str]]
    left_out: set[str] = field(default_factory=set)


def out_of_scope(use: Use) -> bool:
    """Whether a use is one of the out-of-scope tables or a column of one."""
    if use.kind == "table":
        return use.name in OUT_OF_SCOPE_TABLES
    return use.kind == "column" and use.where in OUT_OF_SCOPE_TABLES


def leave_out(uses: Iterable[Use]) -> tuple[list[Use], dict[str, set[str]]]:
    """The uses the report reads, and by kind the names it leaves out: the out-of-scope tables
    and the columns only they use. A column another table also uses keeps that table's uses."""
    uses = list(uses)
    kept = [use for use in uses if not out_of_scope(use)]
    still_read = {(use.kind, use.name) for use in kept}
    left: dict[str, set[str]] = defaultdict(set)
    for use in uses:
        if out_of_scope(use) and (use.kind, use.name) not in still_read:
            left[use.kind].add(use.name)
    return kept, left


def compare(uses: Iterable[Use], model: Model) -> list[KindReport]:
    """For each kind, the names PROTEA uses split into recorded and absent, the retired ones, and
    the ones the report leaves out."""
    uses, left = leave_out(uses)
    by_kind: dict[str, dict[str, list[str]]] = {kind: defaultdict(list) for kind in KINDS}
    for use in uses:
        places = by_kind[use.kind][use.name]
        if use.where not in places:
            places.append(use.where)
    reports = []
    for kind in KINDS:
        places = dict(sorted(by_kind[kind].items()))
        recorded = {name for name in places if name in model.recorded}
        retired = {name: sorted(model.retired[name]) for name in places if name in model.retired}
        absent = {
            name: where for name, where in places.items() if name not in recorded and name not in retired
        }
        mentioned = {name: cards for name in absent if (cards := model.mentions(name))}
        reports.append(KindReport(kind, places, recorded, retired, absent, mentioned, left[kind]))
    return reports


def places_text(places: list[str]) -> str:
    """The first places, as code so that a path's underscores stay text, and how many more."""
    shown = "; ".join(f"`{place}`" for place in places[:PLACES_SHOWN])
    rest = len(places) - PLACES_SHOWN
    return shown + (f"; and {rest} more" if rest > 0 else "")


def out_of_scope_section(reports: list[KindReport]) -> list[str]:
    """What the report leaves out, how many names, and why."""
    left = {r.kind: r.left_out for r in reports}
    tables = sorted(left.get("table", set()))
    columns = left.get("column", set())
    total = len(set().union(*left.values()))
    lines = [
        f"## Out of scope: {total} names",
        "",
        OUT_OF_SCOPE_REASON,
        "The report leaves out these tables and the columns only they use; a column another table",
        "also uses is read from that table alone.",
        "",
        f"- Tables, {len(tables)}: " + (", ".join(f"`{table}`" for table in tables) or "none"),
        f"- Columns only they use: {len(columns)}",
    ]
    missing = sorted(OUT_OF_SCOPE_TABLES - set(tables))
    if missing:
        listed = ", ".join(f"`{table}`" for table in missing)
        lines.append(f"- Listed as out of scope, and not declared by PROTEA: {listed}")
    return [*lines, ""]


def render(
    reports: list[KindReport], notes: list[str], *, protea: str, model: Model, concepts: str
) -> str:
    """The report in Markdown."""
    lines = [
        "# Names PROTEA uses that the semantic model does not record",
        "",
        f"Read from PROTEA: {protea}. Read from the model: {concepts}, version {model.version}.",
        "",
        "A name is recorded when the model holds the same spelling on any card, retired when a card",
        "retires it, and absent when it is neither. Mentioned: an absent code spelling the model holds",
        "inside a longer name, in a where label or in a definition. Out of scope: a name the report",
        "leaves out, as the next section says.",
        "",
        "| Kind | Used | Out of scope | Recorded | Retired, still used | Absent | Absent, mentioned |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for r in reports:
        lines.append(
            f"| {r.kind} | {len(set(r.places) | r.left_out)} | {len(r.left_out)} | "
            f"{len(r.recorded)} | {len(r.retired)} | {len(r.absent)} | {len(r.mentioned)} |"
        )
    used = set().union(*(set(r.places) | r.left_out for r in reports))
    parts = ("left_out", "recorded", "retired", "absent", "mentioned")
    distinct = [len(used), *(len(set().union(*(getattr(r, part) for r in reports))) for part in parts)]
    lines += ["| all kinds, distinct names | " + " | ".join(map(str, distinct)) + " |", ""]
    lines += out_of_scope_section(reports)
    for r in reports:
        scope = f", and {len(r.left_out)} out of scope" if r.left_out else ""
        lines += [f"## {r.kind.capitalize()}: {len(r.absent)} absent of {len(r.places)}{scope}", ""]
        for name, places in r.absent.items():
            mentioned = f". Mentioned on {', '.join(r.mentioned[name])}" if name in r.mentioned else ""
            lines.append(f"- `{name}`: {places_text(places)}{mentioned}")
        if not r.absent:
            lines.append("None.")
        lines.append("")
    retired = [(r.kind, name, cards) for r in reports for name, cards in r.retired.items()]
    lines += [f"## Retired in the model, still used: {len(retired)}", ""]
    lines += [
        f"- {kind} `{name}`: retired on {', '.join(cards)}" for kind, name, cards in retired
    ] or ["None."]
    if notes:
        lines += ["", "## Not read", "", *(f"- {note}" for note in notes)]
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Report the names PROTEA uses that the semantic model does not record."
    )
    parser.add_argument("--protea", type=Path, required=True, help="a PROTEA repository or checkout")
    parser.add_argument(
        "--ref", help="read this revision through git (such as origin/develop), not the files on disk"
    )
    parser.add_argument(
        "--concepts", type=Path, default=CONCEPTS, help="the model's concepts (default: data/concepts.yaml)"
    )
    args = parser.parse_args(argv)
    model = read_model(args.concepts)
    uses, notes = names_in_protea(read_sources(args.protea, args.ref))
    concepts = args.concepts.resolve()
    label = concepts.relative_to(ROOT).as_posix() if concepts.is_relative_to(ROOT) else concepts.name
    protea = describe_revision(args.protea, args.ref)
    sys.stdout.write(render(compare(uses, model), notes, protea=protea, model=model, concepts=label))
    return 0


if __name__ == "__main__":
    sys.exit(main())
