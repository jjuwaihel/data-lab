import pandas as pd
from pipeline.rules import check_nulls, check_positive, check_duplicates, check_stockcode_format, check_cancel_consistency, check_invalid_country, check_date_range


def make_df():
    """4 rows with known problems."""
    return pd.DataFrame({
        "Customer ID": [1.0, None, 3.0, 3.0],
        "Price":       [2.5, 0.0, -1.0, -1.0],
    })


def test_check_nulls_finds_blank_customer():
    result = check_nulls(make_df(), "Customer ID")
    assert isinstance(result, pd.DataFrame)   
    assert len(result) == 1



def test_check_positive_finds_bad_prices():
    result = check_positive(make_df(), "Price")
    assert isinstance(result, pd.DataFrame)
    assert len(result) ==3



def test_check_duplicates_finds_repeat():
    result = check_duplicates(make_df())
    assert isinstance(result, pd.DataFrame)
    assert len(result) == 1

def test_check_cancel_consistency_finds_mismatch():
    df = pd.DataFrame({
        "Invoice":  ["C100", "200", "C300", "400"],
        "Quantity": [-1,      5,     2,     -3],
    })
    result = check_cancel_consistency(df)
    assert len(result) == 2
    
def test_check_stockcode_format():
    df = pd.DataFrame({"StockCode":["85123A","85124A","POST","M","N"]})
    result = check_stockcode_format(df)
    assert len(result)==3

def test_check_invalid_country():
    df = pd.DataFrame({"Country":["Kuwait","Banama","USA","UK","unknown","land"]})
    result = check_invalid_country(df,["unknown","land"])
    assert len(result) ==2



def test_check_date_range_finds_out_of_range():
    df = pd.DataFrame({
        "InvoiceDate": pd.to_datetime([
            "2009-11-30 00:00",      # before start
            "2010-06-15 00:00",      # inside
            "2011-12-09 15:00",      # last day, afternoon
        ]),
    })
    start = pd.Timestamp("2009-12-01")
    end = pd.Timestamp("2011-12-10")
    result = check_date_range(df, "InvoiceDate", start, end)
    assert len(result) == 1



def make_desc_df():
    """4 rows with known problems."""
    return pd.DataFrame({
        "Invoice": ["489434", "489435", "489436", "489437"],
        "Description":       ["item1", None, "item2", None],
    })

def test_check_nulls_finds_blank_description():
    result = check_nulls(make_desc_df(), "Description")
    assert isinstance(result, pd.DataFrame)   
    assert len(result) == 2