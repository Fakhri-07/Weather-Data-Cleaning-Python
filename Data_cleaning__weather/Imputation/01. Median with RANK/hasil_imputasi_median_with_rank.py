import pandas as pd
import numpy as np

# ==========================
# BACA FILE HASIL IMPUTASI
# ==========================
df = pd.read_excel("hasil_imputasi_median.xlsx")

# ==========================
# DATA ACUAN FAKHRI (EVAP, HUJAN, SS, TEMP)
# ==========================
Fakhri = np.array([5, 37, 6, 27])

# ==========================
# FUNGSI PEARSON CORRELATION
# ==========================
def pearson_correlation(row):
    # Ambil nilai-nilai dalam urutan yang sama
    x = np.array([
        row["EVAPORATION (mm)"],
        row["Hujan (mm)"],
        row["SS"],
        row["TEMP"]
    ])
    # Hitung korelasi Pearson antara x dan Fakhri
    corr_matrix = np.corrcoef(x, Fakhri)
    r = corr_matrix[0, 1]
    # Jika std dev nol, korelasi tidak terdefinisi -> anggap 0
    if np.isnan(r):
        return 0.0
    return r

# Terapkan ke setiap baris
df["Pearson_Correlation"] = df.apply(pearson_correlation, axis=1)

# ==========================
# KATEGORI BERDASARKAN NILAI KORELASI
# (semakin tinggi korelasi, semakin mirip)
# ==========================
def kategori_korelasi(r):
    if r >= 0.75:
        return "Sangat Tinggi"   # sangat mirip
    elif r >= 0.50:
        return "Tinggi"
    elif r >= 0.25:
        return "Sedang"
    elif r >= 0.00:
        return "Rendah"
    else:
        return "Sangat Rendah"   # korelasi negatif

df["Kategori"] = df["Pearson_Correlation"].apply(kategori_korelasi)

# ==========================
# REKAP
# ==========================
# Urutan kategori dari yang paling tinggi ke rendah (mirip)
kategori_order = ["Sangat Tinggi", "Tinggi", "Sedang", "Rendah", "Sangat Rendah"]
rekap = df["Kategori"].value_counts().reindex(kategori_order, fill_value=0)

print("\n=== REKAP PEARSON CORRELATION ===")
print(rekap)
print("\nTotal Data =", len(df))

# ==========================
# SIMPAN
# ==========================
with pd.ExcelWriter("hasil_pearson_median.xlsx") as writer:
    df.to_excel(writer, sheet_name="Hasil", index=False)
    pd.DataFrame({
        "Kategori": rekap.index,
        "Jumlah Data": rekap.values
    }).to_excel(writer, sheet_name="Rekap", index=False)

print("\nFile tersimpan: hasil_pearson_median.xlsx")