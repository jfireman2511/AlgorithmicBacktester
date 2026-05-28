import pandas as pd
import numpy as np
import math
import yfinance as yf

# get the data from yahoo finance using yfinance, drop columns with missing values,adjust for splits and dividends, keep important columns only and flatten the matrix 
def fetch_data(ticker:str, start:str, end:str)->pd.DataFrame:
    df = yf.download(ticker, start=start, end=end, auto_adjust=True)
    df.columns=df.columns.droplevel(1)
    df = df[["Open","High","Low","Close","Volume"]].dropna()
    return df

df = fetch_data("BEL.NS","2016-01-01","2026-05-24")

# Adding indiactors to the dataframe to feed into the signal engine
def add_indicators(df: pd.DataFrame, fast: int = 20, slow: int=50,rsi_period = 14, atr_period=14):

    #SMA
    df["sma_fast"]=df["Close"].rolling(fast).mean()
    df["sma_slow"]=df["Close"].rolling(slow).mean()

    #EMA
    df["ema_fast"]=df["Close"].ewm(span=fast, adjust=False).mean()

    #RSI
    delta = df["Close"].diff()
    gain = delta.clip(lower=0).rolling(rsi_period).mean()
    loss = (-delta.clip(upper=0)).rolling(rsi_period).mean()
    df["rsi"] = 100-(100/(1+(gain/loss)))

    #MACD
    ema_12 = df["Close"].ewm(span=12, adjust=False).mean()
    ema_26 = df["Close"].ewm(span=26, adjust=False).mean()
    df["macd"] = ema_12 - ema_26
    df["macd_signal"] = df["macd"].ewm(span=9, adjust=False).mean()
    df["macd_hist"]= df["macd"]-df["macd_signal"]

    #Bollinger Bands
    sma_20 = df["Close"].rolling(20).mean()
    std_20 = df["Close"].rolling(20).std()
    df["bb_upper"]= sma_20+2*std_20
    df["bb_lower"]=sma_20-2*std_20
    df["bb_width"]=(df["bb_upper"]-df["bb_lower"])/sma_20
    df["bb_pct"]=(df["Close"]-df["bb_lower"])/(df["bb_upper"]-df["bb_lower"])

    #ATR
    tr = pd.concat([
        df["High"]-df["Low"],
        df["High"]-df["Close"].shift().abs(),
        df["Low"]-df["Close"].shift().abs()
    ],axis=1).max(axis=1)
    df["atr"]=tr.rolling(atr_period).mean()
    return df

add_indicators(df)
# print(df.to_string())
print(df)