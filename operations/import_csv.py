import os
import pandas as pd

def load_csv(file_path):
    if not os.path.exists(file_path):
        raise FileNotFoundError("File tidak ditemukan")
    df = pd.read_csv(file_path)
    return df

def get_numeric_columns(df):
    # Ambil kolom numerik saja untuk regresi
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    return numeric_cols
