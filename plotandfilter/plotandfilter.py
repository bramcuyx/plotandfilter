"""Interactive DataFrame row filtering utilities.

This module provides a utility for iterating through rows in a pandas
DataFrame, plotting each row, and selecting rows to keep based on user input.
"""

from __future__ import annotations

from collections.abc import Callable
from typing import TYPE_CHECKING

import pandas as pd

if TYPE_CHECKING:
    from matplotlib.figure import Figure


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


async def interactive_row_filter_with_buttons(
    df: pd.DataFrame,
    plot_func: Callable[[pd.Series], Figure],
) -> pd.DataFrame:
    """Interactively select rows using buttons displayed below each plot.

    This async function is intended for Jupyter environments using the
    ``ipympl`` backend, such as VS Code's Interactive Window. The plotting
    callback must return a Matplotlib Figure and must not call ``plt.show()``.
    """
    import asyncio

    import matplotlib.pyplot as plt
    from IPython.display import display
    from matplotlib.figure import Figure as MatplotlibFigure
    from matplotlib.widgets import Button

    selected_rows = []
    display_handle = None

    for idx, row in df.iterrows():
        fig = plot_func(row)
        if not isinstance(fig, MatplotlibFigure):
            raise TypeError("plot_func must return a Matplotlib Figure.")

        fig.subplots_adjust(bottom=0.22)
        loop = asyncio.get_running_loop()
        decision_future = loop.create_future()

        def choose(decision: str) -> None:
            if not decision_future.done():
                decision_future.set_result(decision)

        button_axes = [
            fig.add_axes([0.08, 0.04, 0.24, 0.1]),
            fig.add_axes([0.38, 0.04, 0.24, 0.1]),
            fig.add_axes([0.68, 0.04, 0.24, 0.1]),
        ]
        buttons = [
            Button(button_axes[0], "Keep"),
            Button(button_axes[1], "Skip"),
            Button(button_axes[2], "Stop"),
        ]
        buttons[0].on_clicked(lambda _event: choose("keep"))
        buttons[1].on_clicked(lambda _event: choose("skip"))
        buttons[2].on_clicked(lambda _event: choose("stop"))
        fig.canvas.mpl_connect("close_event", lambda _event: choose("stop"))

        if display_handle is None:
            display_handle = display(fig.canvas, display_id=True)
        else:
            display_handle.update(fig.canvas)

        try:
            decision = await decision_future
        finally:
            plt.close(fig)

        if decision == "keep":
            selected_rows.append(idx)
        elif decision == "stop":
            break

    return df.loc[selected_rows]
