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

def check_stockcode_format(df):
    """return rows that the stock code does not start with 5"""
    return df[~df["StockCode"].str.match(r"\d{5}")]

def check_cancel_consistency(df):
    """return invoices starting with C and have quantity more than or equal zero 
    return invoices not starting with C and have quantity less than zero """
    is_cancel = df["Invoice"].str.startswith("C")
    is_negative = df["Quantity"] < 0
    return df[(is_cancel & ~ is_negative) | ( ~ is_cancel & is_negative) ]

def check_invalid_country(df,bad_values):
    """retrun rows with invalid countries"""
    return df[df["Country"].isin(bad_values)]

def check_date_range(df,date_column,start,end):
    """return rows with invoice date out of range """
    return df[(df[date_column] < start )| (df[date_column] >= end)]