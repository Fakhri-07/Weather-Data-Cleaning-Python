import pandas as pd
import numpy as np

# ==========================
# BACA FILE
# ==========================
df = pd.read_excel("hasil_perbaikan.xlsx")

# ==========================
# MISSING VALUE
# ==========================
df.replace([8888, 9999], np.nan, inplace=True)
df = df.replace(r'^\s*$', np.nan, regex=True)

# ==========================
# AFFINITY DEGREE
# 5 kiri + 5 kanan
# ==========================
def affinity_imputation(series, k=5):

    col = series.copy()

    missing_idx = col[col.isna()].index

    for idx in missing_idx:

        neighbors = []

        # ==================
        # CARI KE KIRI
        # ==================
        i = idx - 1

        while i >= 0 and len(neighbors) < k:

            if not pd.isna(col.iloc[i]):

                jarak = abs(idx - i)

                neighbors.append(
                    (col.iloc[i], jarak)
                )

            i -= 1

        # ==================
        # CARI KE KANAN
        # ==================
        kanan = []

        i = idx + 1

        while i < len(col) and len(kanan) < k:

            if not pd.isna(col.iloc[i]):

                jarak = abs(idx - i)

                kanan.append(
                    (col.iloc[i], jarak)
                )

            i += 1

        neighbors.extend(kanan)

        # ==================
        # HITUNG AFFINITY
        # ==================
        total_bobot = 0
        total_nilai = 0

        for nilai, jarak in neighbors:

            bobot = 1 / jarak

            total_bobot += bobot
            total_nilai += nilai * bobot

        if total_bobot > 0:

            col.iloc[idx] = (
                total_nilai / total_bobot
            )

    return col

# ==========================
# KOLOM
# ==========================
kolom_target = [
    "EVAPORATION (mm)",
    "Hujan (mm)",
    "SS",
    "TEMP"
]

for kolom in kolom_target:

    print(f"Memproses {kolom}")

    df[kolom] = affinity_imputation(
        df[kolom],
        k=5
    )

# ==========================
# SIMPAN
# ==========================
df.to_excel(
    "hasil_imputasi_KNN_Affinity.xlsx",
    index=False
)

print("\nImputasi selesai!")