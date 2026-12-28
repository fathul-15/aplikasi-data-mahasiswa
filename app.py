import streamlit as st
import pandas as pd
from pathlib import Path

# ==================================================
# 1. KONFIGURASI HALAMAN
# ==================================================
st.set_page_config(
    page_title="Aplikasi Input Data Mahasiswa",
    page_icon="🎓",
    layout="centered"
)

# ==================================================
# 2. KONFIGURASI FILE CSV
# ==================================================
FOLDER_DATA = Path("data")
FILE_DATA = FOLDER_DATA / "data_mahasiswa.csv"
KOLOM = ["nim", "nama", "kelas"]


# ==================================================
# 3. FUNGSI MENYIAPKAN FILE
# ==================================================
def siapkan_file():
    FOLDER_DATA.mkdir(exist_ok=True)

    if not FILE_DATA.exists():
        data_kosong = pd.DataFrame(columns=KOLOM)
        data_kosong.to_csv(FILE_DATA, index=False)


# ==================================================
# 4. FUNGSI MEMBACA DATA
# ==================================================
def baca_data():
    siapkan_file()

    try:
        data = pd.read_csv(
            FILE_DATA,
            dtype={"nim": str}
        ).fillna("")

        # Memastikan kolom yang dibutuhkan tersedia
        for kolom in KOLOM:
            if kolom not in data.columns:
                data[kolom] = ""

        return data[KOLOM]

    except pd.errors.EmptyDataError:
        return pd.DataFrame(columns=KOLOM)


# ==================================================
# 5. FUNGSI MENYIMPAN DATA
# ==================================================
def simpan_data(data):
    data[KOLOM].to_csv(FILE_DATA, index=False)


# ==================================================
# 6. JUDUL APLIKASI
# ==================================================
st.title("🎓 Aplikasi Input Data Mahasiswa")
st.write("Masukkan NIM, nama, dan kelas mahasiswa.")


# ==================================================
# 7. FORM INPUT
# ==================================================
with st.form("form_mahasiswa", clear_on_submit=True):

    nim = st.text_input("Masukkan NIM")
    nama = st.text_input("Masukkan Nama Mahasiswa")
    progam_studi = st.text_input("Masukkan Program Studi")
    email = st.text_input("Masukkan Email Mahasiswa")

    kelas = st.selectbox(
        "Pilih Kelas",
        ["TI-A", "TI-B", "TI-C", "TI-D", "TI-E"]
    )

    tombol_simpan = st.form_submit_button("Simpan Data")


# ==================================================
# 8. PROSES VALIDASI DAN PENYIMPANAN
# ==================================================
if tombol_simpan:

    nim = nim.strip()
    nama = nama.strip()

    if nim == "" or nama == "":
        st.error("NIM dan nama wajib diisi.")

    else:
        data_lama = baca_data()

        nim_sudah_ada = (
            data_lama["nim"]
            .astype(str)
            .str.casefold()
            .eq(nim.casefold())
            .any()
        )

        if nim_sudah_ada:
            st.error("NIM sudah terdaftar. Gunakan NIM lain.")

        else:
            data_baru = pd.DataFrame([{
                "nim": nim,
                "nama": nama,
                "kelas": kelas
            }])

            data_gabungan = pd.concat(
                [data_lama, data_baru],
                ignore_index=True
            )

            simpan_data(data_gabungan)
            st.success("Data mahasiswa berhasil disimpan!")


# ==================================================
# 9. MENAMPILKAN DATA TERSIMPAN
# ==================================================
st.divider()
st.subheader("Daftar Mahasiswa")

data_mahasiswa = baca_data()

if data_mahasiswa.empty:
    st.info("Belum ada data mahasiswa.")

else:
    st.dataframe(
        data_mahasiswa,
        use_container_width=True,
        hide_index=True
    )

    st.write("Jumlah mahasiswa:", len(data_mahasiswa))


# ==================================================
# 10. INFORMASI LOKASI PENYIMPANAN
# ==================================================
st.caption(f"File penyimpanan: {FILE_DATA}")
st.columns(2)[0].write(f"Folder penyimpanan: {FOLDER_DATA}")
