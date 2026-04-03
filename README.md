# PlotAndFilter

PlotAndFilter is an interactive tool designed to streamline the process of selecting rows from a DataFrame. By plotting each row and presenting it to the user, this tool allows for an intuitive and visual approach to data filtering. 

## Installation

### Option 1: Local clone (development)

With `poetry`:

```bash
git clone git@github.com:bramcuyx/plotandfilter.git
cd plotandfilter
poetry install
```

With `uv`:

```bash
git clone git@github.com:bramcuyx/plotandfilter.git
cd plotandfilter
uv sync --extra dev
```

### Option 2: Add to another project from Git

With `poetry`:

```bash
poetry add "git@github.com:bramcuyx/plotandfilter.git"
```

With `uv`:

```bash
uv add "git@github.com:bramcuyx/plotandfilter.git"
```

## Use In Other Projects

Import the function and pass a simple plotting callback:

```python
import matplotlib.pyplot as plt
import pandas as pd

from plotandfilter.plotandfilter import interactive_row_filter


def plot_row(row: pd.Series) -> None:
    plt.plot(row.values)
    plt.title("Row")
    plt.show()


df = pd.DataFrame({"a": [1, 2, 3], "b": [3, 2, 1]})

filtered_df = interactive_row_filter(df, plot_row)
print(filtered_df)
```

Notes:
- Input `y` to keep a row, `n` to skip it, or `stop` to finish early.

## Development

This project uses pre-commit hooks for formatting checks with `black` and
`isort`.

Install and enable hooks:

```bash
poetry install
poetry run pre-commit install
```

Run hooks manually on all files:

```bash
poetry run pre-commit run --all-files
```
