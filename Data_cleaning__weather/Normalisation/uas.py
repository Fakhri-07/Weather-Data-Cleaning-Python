import pandas as pd
import numpy as np

# =====================================
# BACA FILE
# =====================================
df = pd.read_excel("Uas DATA.xlsx")
df.columns = df.columns.str.strip()

print("Kolom Dataset:")
print(df.columns.tolist())

# =====================================
# FUNGSI BANTU KONVERSI KE FLOAT
# =====================================
def convert_to_float(x):
    if pd.isna(x):
        return np.nan
    if isinstance(x, str):
        x = x.strip().replace(',', '.')
    try:
        return float(x)
    except (ValueError, TypeError):
        return np.nan

# =====================================
# FUNGSI CEK KODE MISSING (8888/9999)
# =====================================
def is_missing_code(val):
    if pd.isna(val):
        return False
    if isinstance(val, (int, float)):
        return val in [8888, 9999]
    try:
        num = float(val)
        return num in [8888.0, 9999.0]
    except:
        return False

# =====================================
# NORMALISASI EVAPORATION
# =====================================
def normalisasi_evaporasi(x):
    val = convert_to_float(x)
    if pd.isna(val):
        return x
    if is_missing_code(val):
        return np.nan
    if val >= 10:
        return val / 10
    return val

# =====================================
# NORMALISASI SS
# =====================================
def normalisasi_ss(x):
    val = convert_to_float(x)
    if pd.isna(val):
        return x
    if is_missing_code(val):
        return np.nan
    if val > 7:
        return val / 10
    return val

# =====================================
# NORMALISASI TEMPERATURE
# =====================================
def normalisasi_temp(x):
    val = convert_to_float(x)
    if pd.isna(val):
        return x
    if is_missing_code(val):
        return np.nan
    if val >= 100:
        return val / 10
    return val

# =====================================
# NORMALISASI HUJAN
# =====================================
def normalisasi_hujan(x):
    val = convert_to_float(x)
    if pd.isna(val):
        return x
    if is_missing_code(val):
        return np.nan
    if val > 150:
        return val / 10
    return val

# =====================================
# TERAPKAN NORMALISASI
# =====================================
df["EVAPORATION (mm)"] = df["EVAPORATION (mm)"].apply(normalisasi_evaporasi)
df["SS"] = df["SS"].apply(normalisasi_ss)
df["TEMP"] = df["TEMP"].apply(normalisasi_temp)
df["Hujan (mm)"] = df["Hujan (mm)"].apply(normalisasi_hujan)

# =====================================
# CEK HASIL
# =====================================
print("\n20 Data Pertama Setelah Normalisasi:")
print(df.head(20))

# =====================================
# LAPORAN JUMLAH NaN (termasuk 8888/9999 yang diubah)
# =====================================
print("\n=== LAPORAN JUMLAH NaN SETELAH NORMALISASI ===")
for col in ["EVAPORATION (mm)", "Hujan (mm)", "SS", "TEMP"]:
    count_nan = df[col].isna().sum()
    total_data = len(df)
    print(f"{col}: {count_nan} data NaN (dari {total_data} data)")

# =====================================
# SIMPAN HASIL
# =====================================
output_file = "hasil_perbaikan.xlsx"
df.to_excel(output_file, index=False)

print("\n================================")
print("NORMALISASI SELESAI")
print("================================")
print("File tersimpan:", output_file)