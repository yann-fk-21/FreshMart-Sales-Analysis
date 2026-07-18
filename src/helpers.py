from pathlib import Path
from typing import Tuple, List

import numpy as np
import pandas as pd

def save_clean_data(df: pd.DataFrame, dir_path: str, file_name: str):

    """
    Saves the cleaned dataset to a specified directory.

    Args:
        df: The cleaned dataset to be saved.
        dir_path: The directory path where the dataset will be saved.
        file_name: The name of the file where the dataset will be saved.

    Example:
          save_clean_data(df, '../data/processed', 'cleaned_dataset.csv')
    """
    dir_path = Path(dir_path)

    if dir_path.is_dir():
        assert file_name.endswith('.csv')
        print(f"[INFO] Saving the cleaned dataset to {dir_path / file_name}")
        df.to_csv(dir_path / file_name, index=False)
    else:
        print(f"[INFO] {dir_path} directory does not exist. Creating the directory....")
        dir_path.mkdir(parents=True, exist_ok=True)
        assert file_name.endswith('.csv')
        print(f"[INFO] Saving the cleaned dataset to {dir_path / file_name}")
        df.to_csv(dir_path / file_name, index=False)



def calculate_fences(data: pd.Series) -> Tuple[float, float]:
    """
    Calculates the fences for the data.

    Args:
        data: The data for which the fences are to be calculated.

    Returns: A tuple containing the low fence and the high fence.

    Example:
          low_fence, high_fence = calculate_fences(data)
    """
    quantiles = np.quantile(data, [0.25, 0.75])
    low_fence = quantiles[0] - 1.5*(quantiles[1] - quantiles[0])
    high_fence = quantiles[1] + 1.5*(quantiles[1] - quantiles[0])

    return low_fence, high_fence


def find_numeric_val_cat_col(df: pd.DataFrame, columns: List[str]):
    """
    Gets the number of numeric values in each column.

    Args:
        df: DataFrame
        columns: List of column names

    Examples: get_numeric_val(df_categorical, categorical_features)
    """
    for col in columns:
        numeric_val = df[col].str.isnumeric().sum()
        print(f"[INFO] {col}: {numeric_val} numeric values")