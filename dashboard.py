
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set(style="whitegrid")

# Load data
df = pd.read_csv("main_data.csv")

st.title("📊 Dashboard E-Commerce")

# ================================
# FILTER KATEGORI
# ================================
kategori = st.selectbox(
    "Pilih Kategori Produk",
    df["product_category_name_english"].dropna().unique()
)

filtered_df = df[df["product_category_name_english"] == kategori]

# ================================
# 1. DELIVERY TIME VS REVIEW
# ================================
st.subheader("Delivery Time vs Review Score")

fig1, ax1 = plt.subplots()
sns.scatterplot(data=filtered_df, x="delivery_time", y="review_score", ax=ax1)
ax1.set_xlabel("Delivery Time (hari)")
ax1.set_ylabel("Review Score")

st.pyplot(fig1)

# ================================
# 2. DISTRIBUSI HARGA
# ================================
st.subheader("Distribusi Harga Produk")

fig2, ax2 = plt.subplots()
sns.histplot(filtered_df["price"], bins=20, ax=ax2)
ax2.set_xlabel("Harga")

st.pyplot(fig2)

# ================================
# 3. RATA-RATA REVIEW
# ================================
st.subheader("Rata-rata Review Score")

avg_review = filtered_df["review_score"].mean()
st.metric(label="Rata-rata Review", value=round(avg_review, 2))

# ================================
# 4. KATEGORI TERLARIS
# ================================
st.subheader("Top 10 Kategori Terlaris")

top_categories = df.groupby("product_category_name_english")["order_id"].count().sort_values(ascending=False).head(10)

fig3, ax3 = plt.subplots()
top_categories.plot(kind="barh", ax=ax3)
ax3.set_xlabel("Jumlah Penjualan")

st.pyplot(fig3)

# ================================
# INSIGHT
# ================================
st.subheader("Insight")

st.write("- Pengiriman lebih cepat cenderung memiliki review lebih tinggi")
st.write("- Produk harga rendah lebih banyak diminati")
