import pandas as pd

def read_retail_csv(path="data/online_retail_II.csv"):
    """Return a dataframe of online retail II scv file"""
    df = pd.read_csv(path,  parse_dates=["InvoiceDate"])
    return df