# e-commerce-public-dataset
Proyek ini bertujuan untuk menganalisis data E-commerce guna memahami hubungan antara waktu pengiriman (delivery time) dan kepuasan pelanggan (review score), serta mengidentifikasi kategori produk terlaris dan distribusi harga. Hasil analisis disajikan dalam bentuk dashboard interaktif menggunakan Streamlit.

## Setup Environment
- Anaconda
conda create --name main-ds python=3.9 
conda activate main-ds 
pip install -r requirements.txt

- Shell/Terminal
mkdir proyek_analisis_data
cd proyek_analisis_data
pipenv install
pipenv shell
pip install -r requirements.txt

## Cara Menjalankan Dashboard
Masuk ke folder project:
cd submission

jalankan streamlit:
python -m streamlit run dashboard.py

## Struktur Folder
submission/
│
├── dashboard/
│   └── dashboard.py
│
├── data/
│   └── main_data.csv
│
├── notebook.ipynb
├── requirements.txt
└── README.md

## Insight
- Semakin cepat delivery time, semakin tinggi review score
- Pengiriman lama cenderung menghasilkan kepuasan yang lebih rendah
- Terdapat kategori produk dengan penjualan paling dominan
- Mayoritas produk berada pada rentang harga rendah hingga menengah
- Setiap kategori memiliki variasi harga yang berbeda
