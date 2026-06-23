import streamlit as st

st.set_page_config(
    page_title="Profil Biodata Mahasiswa",
    page_icon="🎓",
    layout="centered"
)

st.title("🎓 Profil Biodata Mahasiswa")

st.write("Silakan lengkapi biodata berikut")

# Input Data

nama = st.text_input("Nama Lengkap")

nim = st.text_input("NIM")

jk = st.radio(
    "Jenis Kelamin",
    ["Laki-laki", "Perempuan"]
)

tempat_lahir = st.text_input("Tempat Lahir")

tanggal_lahir = st.date_input("Tanggal Lahir")

alamat = st.text_area("Alamat")

prodi = st.selectbox(
    "Program Studi",
    [
        "Teknik Komputer",
        "Teknik Sipil",
        "Akuntansi",
        "Manajemen Informatika"
    ]
)

semester = st.selectbox(
    "Semester",
    [1,2,3,4,5,6,7,8]
)

email = st.text_input("Email")

no_hp = st.text_input("No HP")

hobi = st.multiselect(
    "Hobi",
    [
        "Membaca",
        "Olahraga",
        "Gaming",
        "Musik",
        "Traveling",
        "Programming"
    ]
)

foto = st.file_uploader(
    "Upload Foto",
    type=["jpg","jpeg","png"]
)

# Tombol

if st.button("Tampilkan Biodata"):

    st.success("Data Berhasil Ditampilkan")

    st.subheader("📋 Biodata Mahasiswa")

    if foto:
        st.image(foto, width=200)

    st.write("**Nama Lengkap :**", nama)
    st.write("**NIM :**", nim)
    st.write("**Jenis Kelamin :**", jk)
    st.write("**Tempat Lahir :**", tempat_lahir)
    st.write("**Tanggal Lahir :**", tanggal_lahir)
    st.write("**Alamat :**", alamat)
    st.write("**Program Studi :**", prodi)
    st.write("**Semester :**", semester)
    st.write("**Email :**", email)
    st.write("**No HP :**", no_hp)
    st.write("**Hobi :**", ", ".join(hobi))