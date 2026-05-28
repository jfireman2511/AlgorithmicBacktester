import pandas as pd
import numpy as np
import math
import yfinance as yf

# get the data from yahoo finance using yfinance, drop columns with missing values,adjust from splits and dividends, keep important columns only and flatten the matrix 
def fetch_data(ticker:str, start:str, end:str)->pd.DataFrame:
    df = yf.download(ticker, start=start, end=end, auto_adjust=True)
    df.columns=df.columns.droplevel(1)
    df = df[["Open","High","Low","Close","Volume"]].dropna()
    return df

df = fetch_data("BEL.NS","2016-01-01","2026-05-24")
print(df)