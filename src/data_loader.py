from pathlib import Path
import pandas as pd

# tidak menggunakan plain "../data/AAPL.csv" agar tidak rusak jika dijalankan dari folder selain root project..
DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "AAPL.csv"


# mengembalikan DataFrame berisi kolom Date dan Close, tanpa baris kosong, terurut berdasarkan tanggal
def load_dataframe(path=DATA_PATH):
    df = pd.read_csv(path, usecols=["Date", "Close"], parse_dates=["Date"])
    return df.dropna().sort_values("Date").reset_index(drop=True)

# list of dict [{"Date": ..., "Close": ...}, ...] sebanyak n baris pertama
def load_records(n=None, path=DATA_PATH):

    df = load_dataframe(path)
    if n is not None:
        df = df.head(n)
    return df.to_dict("records")

# list of float berisi close price sebanyak n baris pertama
def load_close_prices(n=None, path=DATA_PATH):
    df = load_dataframe(path)
    if n is not None:
        df = df.head(n)
    return df["Close"].tolist()
