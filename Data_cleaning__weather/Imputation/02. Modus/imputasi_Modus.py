import pandas as pd
import numpy as np

# Baca file
df = pd.read_excel("hasil_perbaikan.xlsx")

# Ubah kode missing menjadi NaN
df = df.replace([8888, 9999], np.nan)

# Kolom numerik
kolom_numerik = [
    "EVAPORATION (mm)",
    "Hujan (mm)",
    "SS",
    "TEMP"
]

for kolom in kolom_numerik:

    # Konversi ke numerik
    df[kolom] = pd.to_numeric(df[kolom], errors='coerce')

    # Cari modus
    modus = df[kolom].mode()

    if not modus.empty:
        nilai_modus = modus.iloc[0]

        # Isi missing value
        df[kolom] = df[kolom].fillna(nilai_modus)

        print(f"{kolom} -> Modus = {nilai_modus}")

# Simpan hasil
df.to_excel("hasil_imputasi_modus.xlsx", index=False)

print("Imputasi Modus selesai!")