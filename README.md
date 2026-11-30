# coursepy

The Python helper package for this course. We write Python in a **functional
style**: pure functions, immutable data, and types everywhere.

| Instead of | We use | Why |
|---|---|---|
| `pandas` | [`polars`](https://docs.pola.rs) | immutable dataframes, composable expressions |
| `numpy` | [`jax.numpy`](https://docs.jax.dev) | immutable arrays, pure functions, `jit`/`grad`/`vmap` |
| `pip` / `conda` | [`uv`](https://docs.astral.sh/uv/) | fast, reproducible environments |

## 1. Install uv (once)

macOS / Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows (PowerShell):

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Close and reopen your terminal, then check with `uv --version`.

## 2. Create a project for your coursework

```bash
uv init --python 3.13 my-coursework
cd my-coursework
uv add "coursepy @ git+https://github.com/umutozge/coursepy.git"
```

uv creates a `.venv` folder inside the project with Python and all packages.
You never need to "activate" it: prefix commands with `uv run`.

```bash
uv run python -c "import coursepy; print('coursepy installed successfully')"
```

## 3. Upgrading to the newest version

The package is updated during the semester. Before starting a new assignment:

```bash
uv sync --upgrade-package coursepy
```

## Using it

```python
from coursepy.math.peano import from_int, peano_add, to_int
from coursepy.funcy.utils import proc, lproc
from coursepy.typing import Fn, Pred, Nat, TypeIs, override
```

### `coursepy.typing`

A single import for modern typing (Python ≥ 3.12). It re-exports the newest
features from `typing` / `typing_extensions` (`TypeIs`, `ReadOnly`, `override`,
`deprecated`, ...), the abstract collections from `collections.abc`
(`Callable`, `Iterable`, ...), beartype's runtime checkers (`beartype`,
`is_bearable`, `Is`), and some functional aliases:

| Alias | Meaning |
|---|---|
| `Fn[A, B]` | `Callable[[A], B]` |
| `Endo[A]` | `Callable[[A], A]` |
| `Pred[A]` | `Callable[[A], bool]` |
| `BinOp[A]` | `Callable[[A, A], A]` |
| `Thunk[A]` | `Callable[[], A]` |
| `Option[A]` | `A \| None` |
| `Nat`, `Pos` | `int`s that are `>= 0` / `> 0`, checked at runtime |

All functions in `coursepy` are checked at runtime by
[beartype](https://beartype.readthedocs.io): call one with the wrong type and
you get an error immediately, not three functions later.

## JupyterLab

```bash
uv run jupyter lab
```

This uses the project's own environment, so `import coursepy` just works.

## VS Code

Open the project folder, then run **Python: Select Interpreter** from the
Command Palette and pick the one in `.venv` (VS Code usually offers it
automatically). For notebooks, pick the same `.venv` as the kernel.

## Common problems

**`ModuleNotFoundError: No module named 'coursepy'`** — you're running a
Python that isn't the project's `.venv`. Use `uv run ...`, or select `.venv`
in VS Code / Jupyter. To see which Python you're on:

```python
import sys

print(sys.executable)
```

**Install fails mentioning `git`** — install Git first, then rerun.

**Asking for help** — paste the full error text, not a screenshot.

## Without uv (not recommended)

```bash
python -m pip install "coursepy @ git+https://github.com/umutozge/coursepy.git"
```

Requires Python ≥ 3.12.

---

## Developing coursepy

```bash
uv sync                 # create .venv with all dev tools
uv run ruff format .    # format
uv run ruff check .     # lint
uv run pyright          # type check (strict)
uv run pytest           # tests + doctests + hypothesis property tests
uv run pytest --cov     # ...with coverage
```

CI runs all of the above on every push.
