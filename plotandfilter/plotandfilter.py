import pandas as pd
import matplotlib.pyplot as plt

def interactive_row_filter(df, plot_func):
    """
    Loops through rows of a dataframe, displays a plot for each row, and
    allows the user to decide whether to keep the row or skip it.

    Args:
        df (pd.DataFrame): The input dataframe.
        plot_func (function): A function that takes a row of the dataframe as input and makes an appropriate plot. 

    Returns:
        pd.DataFrame: A new dataframe containing only the rows the user chose to keep.
    """
    selected_rows = []

    for idx, row in df.iterrows():
        # Display the plot for the current row
        try:
            plot_func(row)
        except Exception as e:
            print(f"Error: {e}")
            continue
        
        # Ask the user if they want to keep the row
        while True:
            user_input = input(f"Keep row {idx}? (y/n): ").strip().lower()
            if user_input in ('y', 'n', 'stop'):
                break
            else:
                print("Invalid input. Please enter 'y' to keep or 'n' to skip or stop to stop and save current results.")
        # Append the row index if the user chooses to keep it
        if user_input == 'y':
            selected_rows.append(idx)
        elif user_input == 'stop':
            break

    # Create a new dataframe with only the selected rows
    return df.loc[selected_rows]