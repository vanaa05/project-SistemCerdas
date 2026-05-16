import pandas as pd

# membaca dataset
df = pd.read_csv("places_to_eat_in_the_jogja_region.csv")

# rename kolom
df = df.rename(columns={
    'Nama Restoran': 'nama_restoran',
    'Lokasi Restoran': 'lokasi',
    'Harga Rata-Rata Makanan di Toko (Rp)': 'harga',
    'Rating Toko': 'rating',
    'Entertainment': 'entertainment',
    'Keramaian Restoran': 'keramaian'
})

# ambil kolom penting saja
df = df[
    [
        'nama_restoran',
        'lokasi',
        'harga',
        'rating',
        'entertainment',
        'keramaian'
    ]
]

# menghapus tulisan " km"
df['lokasi'] = df['lokasi'].str.replace(' km', '')

# ubah menjadi numerik
df['lokasi'] = pd.to_numeric(df['lokasi'])
df['harga'] = pd.to_numeric(df['harga'])
df['rating'] = pd.to_numeric(df['rating'])
df['entertainment'] = pd.to_numeric(df['entertainment'])
df['keramaian'] = pd.to_numeric(df['keramaian'])

# hapus data kosong
df = df.dropna()

# hapus duplikat
df = df.drop_duplicates()

# simpan dataset bersih
df.to_csv("cleaned_restaurant.csv", index=False)

print("Dataset berhasil dibersihkan!")
print(df.head())