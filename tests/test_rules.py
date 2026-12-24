import pandas as pd
from pipeline.rules import check_nulls, check_positive, check_duplicates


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