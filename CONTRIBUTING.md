# Contributing to protein-function-prediction-semantic-model

protein-function-prediction-semantic-model is the semantic model of protein function
prediction: one versioned description of its concepts, of the components that implement
or document them and of the relations between them. PROTEA (PROtein functional
Embedding-based Annotation), the open science platform of a doctoral thesis on protein
function prediction, is one of its components. Bug reports, questions and pull requests
are welcome.

## Before you start

- Ask questions and report bugs in [issues](https://github.com/frapercan/protein-function-prediction-semantic-model/issues).
- Report security problems privately, as [SECURITY.md](SECURITY.md) explains.
- Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md).
- For a change larger than a fix, open an issue first, so that the design is agreed before
  the code is written.

## Branches

`develop` is the development branch and `main` holds released versions. Branch from
`develop`, name the branch by what it does (`feat/...`, `fix/...`, `docs/...`,
`chore/...`) and open the pull request against `develop`. Where `develop` does not exist
yet, branch from `main` and target `main`.

## Pull requests

- Open every pull request as a **draft**, and mark it ready for review only when it is
  complete and its checks pass. The maintainer merges pull requests.
- One purpose per pull request. Its description says why the change is made and how it
  was checked.
- Commit messages and descriptions are written in English and carry no attribution
  lines added by coding assistants (co-author trailers, session links, "generated with"
  footers); the `coauthor-guard` check fails a pull request that carries one.

## Local checks

Run what the continuous integration runs before you push:

```sh
uv sync --frozen
uv run python scripts/build.py
uv run pytest
```

## Writing

- English, with plain punctuation: no em-dashes, no typographic quotes.
- Descriptive names rather than acronyms. One concept keeps one name in code,
  documentation and data; the project's names are recorded in the
  [semantic model](https://github.com/frapercan/protein-function-prediction-semantic-model).

## Names

A concept's canonical name is accepted by the maintainer. A pull request proposes a card
or a change to one, rebuilds the generated files and the glossary with
`scripts/build.py`, and passes `uv run pytest`, which also checks that the generated
files are up to date.

## Licence

This repository is released into the public domain under the [Unlicense](LICENSE). By
contributing you agree that your contribution is released under the same licence.
