import pandas as pd
import numpy as np

from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer

# Baca file
df = pd.read_excel("hasil_perbaikan.xlsx")

# Ubah kode missing khusus jika ada
df = df.replace([8888, 9999], np.nan)

# Kolom numerik
fitur = [
    "EVAPORATION (mm)",
    "Hujan (mm)",
    "SS",
    "TEMP"
]

# Pastikan numerik
for col in fitur:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("Missing sebelum imputasi:")
print(df[fitur].isnull().sum())

# MICE
imputer = IterativeImputer(
    random_state=42,
    max_iter=20
)

df[fitur] = imputer.fit_transform(df[fitur])

print("\nMissing sesudah imputasi:")
print(df[fitur].isnull().sum())

# Simpan hasil
df.to_excel("hasil_imputasi_mice.xlsx", index=False)

print("\nImputasi MICE berhasil!")