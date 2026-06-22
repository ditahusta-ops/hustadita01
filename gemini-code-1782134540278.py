import streamlit as str
import pandas as pd

# Konfigurasi halaman utama
str.set_page_config(page_title="Rekomendasi Kue Tradisional", layout="wide")

str.title("🍰 Eksplorasi Data Kue Tradisional")
str.write("Aplikasi ini menampilkan dan memfilter data kue berdasarkan bahan dasarnya.")

# Membaca dataset
# Pastikan file 'cake_dataset 2.csv' berada di folder yang sama dengan file app.py ini di GitHub
try:
    df = pd.read_csv("cake_dataset 2.csv")
    
    # 1. Sidebar untuk Filter
    str.sidebar.header("Filter Bahan Utama")
    
    # Mengambil daftar kolom bahan (semua kolom selain kolom pertama 'Kue')
    daftar_bahan = df.columns[1:].tolist()
    
    # Pilihan multi-select untuk pengguna
    bahan_terpilih = str.sidebar.multiselect(
        "Pilih bahan yang ingin dicari:",
        options=daftar_bahan,
        default=[]
    )
    
    # Pencarian berdasarkan nama kue
    cari_nama = str.sidebar.text_input("Cari nama kue:", "")

    # 2. Logika Filter Data
    df_filtered = df.copy()
    
    # Filter berdasarkan bahan (jika ada yang dipilih, nilainya harus 1)
    if bahan_terpilih:
        for bahan in bahan_terpilih:
            df_filtered = df_filtered[df_filtered[bahan] == 1]
            
    # Filter berdasarkan nama
    if cari_nama:
        df_filtered = df_filtered[df_filtered['Kue'].str.contains(cari_nama, case=False, na=False)]

    # 3. Menampilkan Hasil
    col1, col2 = str.columns([3, 1])
    
    with col1:
        str.subheader("Daftar Kue")
        if not df_filtered.empty:
            str.dataframe(df_filtered, use_container_width=True)
        else:
            str.warning("Tidak ada kue yang cocok dengan kombinasi bahan atau nama tersebut.")
            
    with col2:
        str.subheader("Ringkasan")
        str.metric(label="Jumlah Kue Ditemukan", value=len(df_filtered))
        
        if bahan_terpilih:
            str.write("**Bahan aktif terpilih:**")
            for b in bahan_terpilih:
                str.write(f"- {b}")

except FileNotFoundError:
    str.error("Waduh! File 'cake_dataset 2.csv' tidak ditemukan. Pastikan file tersebut sudah diunggah ke repositori GitHub Anda di folder yang sama.")