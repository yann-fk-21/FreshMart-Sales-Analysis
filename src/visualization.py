import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

from pathlib import Path


def plot_histogram(df: pd.Series, title: str, bins: int=10, is_saveded: bool=True):

    """
    Creates a histogram plot of the given series.

    Args:
        df: The series to plot.
        title: The title of the plot.
        bins: The number of bins for the histogram.

    Example: plot_histogram(df, 'Temperature', 10)
    """
    plt.figure(figsize=(10, 6))
    plt.title(title, fontsize=16, fontweight='bold')
    sns.histplot(df, bins=bins, kde=True, color='skyblue', edgecolor='black')
    plt.show()
    if is_saveded:
        save_plot(plt.gcf(), '../reports/figures', f'{title}_histogram.png')

def save_plot(plot, dirpath, filename):
    """
    Saves the plot to the specified directory.

    Args:
        plot: The plot to save.
        dirpath: The directory path where the plot will be saved.
        filename: The name of the file where the plot will be saved.

    Example: save_plot(plt.gcf(), '../reports/figures', 'temperature_histogram.png')
    """
    dirpath = Path(dirpath)

    if dirpath.is_dir():
        assert filename.endswith('.png')
        plot.savefig(dirpath / filename)
    else:
        print(f"[INFO] {dirpath} directory does not exist. Creating the directory....")
        assert filename.endswith('.png')
        dirpath.mkdir(parents=True, exist_ok=True)
        plot.savefig(dirpath / filename)
