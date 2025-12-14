import pandas as pd
import matplotlib.pyplot as plt


def show_tv_sales_graph():
    """
    Displays a scatter plot of TV Advertising Budget vs Sales.
    This function is called from the GUI button.
    """

    # Load dataset
    df = pd.read_csv("data/advertising.csv")

    # Remove unnecessary index column if it exists
    if "Unnamed: 0" in df.columns:
        df = df.drop(columns=["Unnamed: 0"])

    # Create scatter plot
    plt.figure()
    plt.scatter(df["TV"], df["Sales"])
    plt.xlabel("TV Advertising Budget")
    plt.ylabel("Sales")
    plt.title("TV Advertising vs Sales")
    plt.show()
