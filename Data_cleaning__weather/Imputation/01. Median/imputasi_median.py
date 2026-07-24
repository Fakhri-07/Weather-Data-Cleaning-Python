import pandas as pd
import numpy as np

# Membaca file Excel
df = pd.read_excel("hasil_perbaikan.xlsx")

# Mengubah kode missing khusus menjadi NaN
df = df.replace([8888, 9999], np.nan)

# Kolom yang akan diimputasi
kolom_numerik = [
    "EVAPORATION (mm)",
    "Hujan (mm)",
    "SS",
    "TEMP"
]

# Menampilkan jumlah missing sebelum imputasi
print("Missing Value Sebelum Imputasi:")
print(df[kolom_numerik].isnull().sum())

# Imputasi Median
for kolom in kolom_numerik:

    # Pastikan data numerik
    df[kolom] = pd.to_numeric(df[kolom], errors='coerce')

    # Hitung median
    nilai_median = df[kolom].median()

    # Isi missing value dengan median
    df[kolom] = df[kolom].fillna(nilai_median)

    print(f"{kolom} -> Median = {nilai_median}")

# Menampilkan jumlah missing sesudah imputasi
print("\nMissing Value Setelah Imputasi:")
print(df[kolom_numerik].isnull().sum())

# Simpan hasil
df.to_excel("hasil_imputasi_median.xlsx", index=False)

print("\nImputasi Median berhasil!")



# import pandas as pd
# import numpy as np

# # Membaca file Excel
# df = pd.read_excel("hasil_normalisasi.xlsx")

# # Mengubah kode missing khusus menjadi NaN (jika ada)
# df = df.replace([8888, 9999], np.nan)

# # Menampilkan jumlah missing sebelum imputasi
# print("Missing Value Sebelum Imputasi:")
# print(df.isnull().sum())

# # Pilih hanya kolom numerik
# kolom_numerik = df.select_dtypes(include=['number']).columns

# # Imputasi Median
# for kolom in kolom_numerik:
#     median = df[kolom].median()
#     df[kolom] = df[kolom].fillna(median)

# # Menampilkan jumlah missing sesudah imputasi
# print("\nMissing Value Setelah Imputasi:")
# print(df.isnull().sum())

# # Simpan hasil
# df.to_excel("hasil_imputasi_median.xlsx", index=False)

# print("\nImputasi Median berhasil!")