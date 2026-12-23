import pandas as pd


def check_nulls(df, column):
    """return rows where 'column' is empty"""
    return df[df[column].isna()]


def check_positive(df, column):
    """Return rows where `column` is zero or negative."""
    return df[df[column] <= 0]

def check_duplicates(df):
    """Return rows that exactly repeat an earlier row."""
    return df[df.duplicated()]
