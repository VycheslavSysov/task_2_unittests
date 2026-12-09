# task_2_unittests

Unit tests for the "tricky reverse" function from the previous task, written
with the standard `unittest` library plus `unittest-parametrize`, and measured
with `coverage`.

## What the function does

`get_tricky_revers(text)` reverses **only the letters** of each word (words
are separated by spaces). Every non-letter character stays on its original
position.

If the **first non-letter character** of a word is `0`, that zero is doubled.
The word length is preserved, so the last non-letter character falls out.

| Input            | Output           |
|------------------|------------------|
| `abcd efgh`      | `dcba hgfe`      |
| `2a%bcd efg!h`   | `2d%cba hgf!e`   |
| `as01! hgf_0ert` | `sa001 tre_0fgh` |

### Non-string input

If the argument is not a string, the function raises `TypeError` with a clear
message instead of failing somewhere inside:

```python
from trickyreverse import get_tricky_revers

get_tricky_revers(123)  # TypeError: Expected str, got int
```

## Project structure

```
task_2_unittests/
├── .coveragerc            # coverage settings (measure only the package)
├── .flake8                # linter settings (max-line-length = 88)
├── .gitignore
├── README.md
├── requirements-dev.txt   # dev tools: coverage, flake8, black, unittest-parametrize
├── trickyreverse/
│   ├── __init__.py        # re-exports get_tricky_revers
│   └── trickyreverse.py   # implementation
└── tests/
    ├── __init__.py
    └── unit_tests.py      # unittest test cases
```

## Setup

Create and activate a virtual environment, then install the dev tools:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
```

The package itself has no third-party dependencies.

## Usage

```python
from trickyreverse import get_tricky_revers

print(get_tricky_revers("abcd efgh"))  # dcba hgfe
```

## Running the tests

Run all commands from the project root.

```bash
python -m unittest tests.unit_tests -v
```

or with test discovery (the file name does not match the default `test*.py`
pattern, so `-p` is required):

```bash
python -m unittest discover -s tests -p "*tests.py"
```

The test class defines two parametrized tests (via `unittest-parametrize`).
Each parameter set runs as a separate test with a readable id, so the run
reports 16 tests:

- `test_typical_input` checks typical string input: the examples from the
  task plus edge cases (only non-letters, a single leading zero, double
  spaces). Example id: `test_typical_input_leading_zero_doubled`.
- `test_non_string_input` checks atypical input (`None`, numbers, `bool`,
  `list`, `tuple`, `dict`, `bytes`) and expects `TypeError` for each value.
  Example id: `test_non_string_input_bytes`.

## Coverage

```bash
coverage run -m unittest tests.unit_tests
coverage report
```

Current result:

```
Name                             Stmts   Miss  Cover   Missing
--------------------------------------------------------------
trickyreverse/__init__.py            2      0   100%
trickyreverse/trickyreverse.py      29      0   100%
--------------------------------------------------------------
TOTAL                               31      0   100%
```

The requirement is more than 90%. For a line-by-line HTML report:

```bash
coverage html    # then open htmlcov/index.html
```

## Code style

The code follows PEP 8. flake8 is configured to the black line length
(88 characters), so the two tools do not contradict each other:

```bash
black trickyreverse tests
flake8 trickyreverse tests
```

