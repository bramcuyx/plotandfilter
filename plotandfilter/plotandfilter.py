"""Interactive DataFrame row filtering utilities.

This module provides a utility for iterating through rows in a pandas
DataFrame, plotting each row, and selecting rows to keep based on user input.
"""

from collections.abc import Callable

import pandas as pd


def interactive_row_filter(
    df: pd.DataFrame,
    plot_func: Callable[[pd.Series], None],
) -> pd.DataFrame:
    """Interactively select rows from a DataFrame.

    Each row is plotted using ``plot_func`` and the user is prompted to decide
    whether to keep the row. Accepted inputs are ``"y"`` to keep, ``"n"`` to
    skip, and ``"stop"`` to end the process early.

    Parameters
    ----------
    df : pandas.DataFrame
        Input DataFrame whose rows are inspected interactively.
    plot_func : collections.abc.Callable[[pandas.Series], None]
        Callable that receives a row as a pandas Series and produces a plot.

    Returns
    -------
    pandas.DataFrame
        A DataFrame containing only the rows selected by the user.
    """
    selected_rows = []

    for idx, row in df.iterrows():
        # Display the plot for the current row
        try:
            plot_func(row)
        except Exception as err:
            print(f"Error: {err}")
            continue

        # Ask the user if they want to keep the row
        while True:
            user_input = input(f"Keep row {idx}? (y/n): ").strip().lower()
            if user_input in ("y", "n", "stop"):
                break
            else:
                print(
                    "Invalid input. Please enter 'y' to keep or 'n' to skip "
                    "or stop to stop and save current results."
                )
        # Append the row index if the user chooses to keep it
        if user_input == "y":
            selected_rows.append(idx)
        elif user_input == "stop":
            break

    # Create a new dataframe with only the selected rows
    return df.loc[selected_rows]
