import pandas as pd

def transform_date_to_day_month_year(df: pd.DataFrame, date: str="Date",
                                     is_month_str:bool=True) -> pd.DataFrame:

    """
    Creates new columns for day, month and year from the given date column.

    Args:
        df: DataFrame
        date: Name of the date column

    Returns: DataFrame with new columns for day, month and year.

    Example: transform_date_to_day_month_year(df, 'Date')
    """

    month_str = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December']

    df[date] = pd.to_datetime(df[date])
    df['Day'] = df[date].dt.day
    df['Month'] = df[date].dt.month
    df['Year'] = df[date].dt.year

    df.drop(columns=[date], inplace=True)

    if is_month_str:
        df['Month'] = df['Month'].apply(lambda x: month_str[x-1])

    return df

def transform_time_to_hour_minute_period(df: pd.DataFrame, time: str,
                                         has_am_pm_format: bool=False) -> pd.DataFrame:

    """
    Creates new columns for hour, minute and period from the given time column.

    Args:
        df: DataFrame
        time: Name of the time column
        has_am_pm_format: Whether the time column has AM/PM format

    Returns: DataFrame with new columns for hour, minute and period.

    Example: transform_time_to_hour_minute_period(df, 'Time', has_am_pm_format=True)
    """

    if has_am_pm_format:
        df['Period Time'] = df[time].apply(lambda time_value: time_value.split(' ')[1])
        df[time] = df[time].apply(lambda time_value: time_value.split(' ')[0])

    df['Hour'] = df[time].apply(lambda time_value: time_value.split(':')[0])
    df['Minute'] = df[time].apply(lambda time_value: time_value.split(':')[1])

    df['Hour'] = df['Hour'].astype(int)
    df['Minute'] = df['Minute'].astype(int)

    df.drop(columns=[time], inplace=True)

    return df
