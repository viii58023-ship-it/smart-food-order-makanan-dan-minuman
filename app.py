
import streamlit as st
from abc import ABC, abstractmethod

# ==========================================
# 1. ABSTRACTION
# ==========================================

class Produk(ABC):

    def __init__(self, nama, harga):
        self.__nama = nama
        self.__harga = harga

    @property
    def nama(self):
        return self.__nama

    @property
    def harga(self):
        return self.__harga

    @harga.setter
    def harga(self, nilai):
        if nilai > 0:
            self.__harga = nilai
        else:
            raise ValueError("Harga harus lebih dari 0")

    @abstractmethod
    def informasi(self):
        pass


# ==========================================
# 2. POLYMORPHISM DAN INHERITANCE
# ==========================================

class Makanan(Produk):

    def informasi(self):
        return "Kategori: Makanan"


class Minuman(Produk):

    def informasi(self):
        return "Kategori: Minuman"


# ==========================================
# 3. CLASS SMART HOME
# ==========================================

class SmartHome(ABC):

    def __init__(self, nama):
        self.__nama = nama
        self.__status = False

    @property
    def nama(self):
        return self.__nama

    @property
    def status(self):
        return self.__status

    def aktifkan(self):
        self.__status = True

    def matikan(self):
        self.__status = False

    @abstractmethod
    def operasikan(self):
        pass


class Lampu(SmartHome):

    def operasikan(self):
        if self.status:
            return "Lampu ruang makan menyala!"
        return "Lampu ruang makan mati!"


class AC(SmartHome):

    def operasikan(self):
        if self.status:
            return "AC ruang makan aktif!"
        return "AC ruang makan mati!"


# ==========================================
# 4. CLASS ORDER / PESANAN
# ==========================================

class Pesanan:

    def __init__(self):
        self.__keranjang = []

    def tambah_produk(self, produk, jumlah):

        if jumlah <= 0:
            raise ValueError("Jumlah harus lebih dari 0")

        self.__keranjang.append({
            "produk": produk,
            "jumlah": jumlah,
            "subtotal": produk.harga * jumlah
        })

    @property
    def keranjang(self):
        return list(self.__keranjang)

    def hitung_total(self):
        return sum(
            item["subtotal"]
            for item in self.__keranjang
        )

    def kosongkan(self):
        self.__keranjang.clear()


# ==========================================
# 5. DATA PRODUK
# ==========================================

produk = {
    "Nasi Goreng": Makanan("Nasi Goreng", 20000),
    "Sate Ayam": Makanan("Sate Ayam", 25000),
    "Ayam Geprek": Makanan("Ayam Geprek", 18000),
    "Bakso": Makanan("Bakso", 15000),
    "Es Teh": Minuman("Es Teh", 5000),
    "Jus Jeruk": Minuman("Jus Jeruk", 8000),
    "Kopi": Minuman("Kopi", 10000)
}


# ==========================================
# 6. KONFIGURASI STREAMLIT
# ==========================================

st.set_page_config(
    page_title="Smart Food Order",
    page_icon="🍔",
    layout="wide"
)


# ==========================================
# 7. LOAD CSS
# ==========================================

def load_css():
    try:
        with open("style.css", encoding="utf-8") as file:
            css = file.read()

        st.markdown(
            f"<style>{css}</style>",
            unsafe_allow_html=True
        )

    except FileNotFoundError:
        st.warning("File style.css tidak ditemukan.")


load_css()


# ==========================================
# 8. SESSION STATE
# ==========================================

if "pesanan" not in st.session_state:
    st.session_state.pesanan = Pesanan()

if "checkout" not in st.session_state:
    st.session_state.checkout = False

if "lampu_status" not in st.session_state:
    st.session_state.lampu_status = False

if "ac_status" not in st.session_state:
    st.session_state.ac_status = False

if "riwayat" not in st.session_state:
    st.session_state.riwayat = []


# ==========================================
# 9. OBJECT SMART HOME
# ==========================================

lampu = Lampu("Lampu Ruang Makan")
ac = AC("AC Ruang Makan")

# Sinkronisasi status perangkat
if st.session_state.lampu_status:
    lampu.aktifkan()

if st.session_state.ac_status:
    ac.aktifkan()


# ==========================================
# 10. HELPER METHOD
# ==========================================

def rupiah(nilai):
    return "Rp {:,.0f}".format(nilai).replace(",", ".")


pesanan = st.session_state.pesanan

emoji_menu = {
    "Nasi Goreng": "🍛",
    "Sate Ayam": "🍢",
    "Ayam Geprek": "🍗",
    "Bakso": "🍜",
    "Es Teh": "🧋",
    "Jus Jeruk": "🍹",
    "Kopi": "☕"
}


# ==========================================
# 11. HEADER
# ==========================================

st.markdown(
    """
    <div class="hero">
        <div class="hero-label">SMART FOOD & SMART HOME</div>
        <h2>Good Food, Smart Living! 🍔</h2>
        <p>
            Pesan makanan favorit dan nikmati
            kenyamanan ruang makan pintar Anda.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 12. SIDEBAR NAVIGASI
# ==========================================

with st.sidebar:

    st.markdown(
        """
        <div class="sidebar-brand">
            <div style="font-size:42px;">🍔</div>
            <h2>SmartFood</h2>
            <p>FOOD & SMART HOME SYSTEM</p>
        </div>
        """,
        unsafe_allow_html=True
    )

    halaman = st.radio(
        "MAIN MENU",
        [
            "Dashboard",
            "Menu Makanan",
            "Keranjang",
            "Smart Home",
            "Riwayat Transaksi"
        ]
    )

    st.divider()

    st.caption("Smart Living System")


# ==========================================
# 13. DASHBOARD
# ==========================================

if halaman == "Dashboard":

    st.title("Dashboard")

    col1, col2, col3 = st.columns(3)

    jumlah_item = sum(
        x["jumlah"] for x in pesanan.keranjang
    )

    with col1:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-label">TOTAL MENU</div>
                <div class="stat-value">{len(produk)}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col2:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-label">ITEM KERANJANG</div>
                <div class="stat-value">{jumlah_item}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with col3:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-label">TOTAL PEMBAYARAN</div>
                <div class="stat-value">
                    {rupiah(pesanan.hitung_total())}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.divider()

    st.subheader("⭐ Menu Favorit")

    kolom = st.columns(4)

    for i, (nama, item_produk) in enumerate(
        list(produk.items())[:4]
    ):

        with kolom[i]:

            st.markdown(
                f"""
                <div class="food-card">
                    <div class="food-emoji">
                        {emoji_menu[nama]}
                    </div>
                    <div class="food-name">{nama}</div>
                    <div class="food-description">
                        {item_produk.informasi()}
                    </div>
                    <div class="food-price">
                        {rupiah(item_produk.harga)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

    st.subheader("🏠 Smart Home Status")

    a, b = st.columns(2)

    with a:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-label">💡 LAMPU</div>
                <div class="stat-value">
                    {"🟢 ON" if lampu.status else "🔴 OFF"}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with b:
        st.markdown(
            f"""
            <div class="stat-card">
                <div class="stat-label">❄️ AC</div>
                <div class="stat-value">
                    {"🟢 ON" if ac.status else "🔴 OFF"}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )


# ==========================================
# 14. MENU PEMESANAN
# ==========================================

elif halaman == "Menu Makanan":

    st.title("🍽️ Menu Makanan dan Minuman")

    kategori = st.selectbox(
        "Pilih Kategori:",
        ["Semua", "Makanan", "Minuman"]
    )

    daftar_produk = [
        (nama, item)
        for nama, item in produk.items()
        if kategori == "Semua"
        or item.informasi() == f"Kategori: {kategori}"
    ]

    kolom = st.columns(3)

    for i, (nama, item_produk) in enumerate(daftar_produk):

        with kolom[i % 3]:

            st.markdown(
                f"""
                <div class="food-card">
                    <div class="food-emoji">
                        {emoji_menu[nama]}
                    </div>
                    <div class="food-name">{nama}</div>
                    <div class="food-description">
                        {item_produk.informasi()}
                    </div>
                    <div class="food-price">
                        {rupiah(item_produk.harga)}
                    </div>
                </div>
                """,
                unsafe_allow_html=True
            )

            jumlah = st.number_input(
                f"Jumlah {nama}",
                min_value=1,
                max_value=100,
                value=1,
                key=f"jumlah_{nama}"
            )

            if st.button(
                "➕ Tambahkan Pesanan",
                key=f"tambah_{nama}",
                use_container_width=True
            ):

                pesanan.tambah_produk(item_produk, jumlah)

                st.session_state.checkout = False

                st.success(f"{nama} berhasil ditambahkan!")


# ==========================================
# 15. KERANJANG PESANAN
# ==========================================

elif halaman == "Keranjang":

    st.title("🛒 Keranjang Pesanan")

    if pesanan.keranjang:

        for i, item_keranjang in enumerate(pesanan.keranjang):

            col1, col2, col3 = st.columns([3, 1, 2])

            with col1:
                st.write(
                    f"**{i+1}. {item_keranjang['produk'].nama}**"
                )

            with col2:
                st.write(f"x {item_keranjang['jumlah']}")

            with col3:
                st.write(
                    f"**{rupiah(item_keranjang['subtotal'])}**"
                )

        st.divider()

        total = pesanan.hitung_total()

        st.markdown(
            f"""
            <div class="checkout-card">
                <div class="stat-label">TOTAL PEMBAYARAN</div>
                <div class="checkout-total">
                    {rupiah(total)}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        col3, col4 = st.columns(2)

        with col3:

            if st.button(
                "✅ Checkout Pesanan",
                use_container_width=True
            ):

                total_checkout = pesanan.hitung_total()

                jumlah_checkout = sum(
                    x["jumlah"] for x in pesanan.keranjang
                )

                # Simpan riwayat transaksi
                st.session_state.riwayat.append({
                    "nomor": len(st.session_state.riwayat) + 1,
                    "total": total_checkout,
                    "jumlah": jumlah_checkout
                })

                st.session_state.checkout = True

                # Aktifkan Smart Home
                lampu.aktifkan()
                ac.aktifkan()

                st.session_state.lampu_status = True
                st.session_state.ac_status = True

                # Kosongkan keranjang
                pesanan.kosongkan()

                st.rerun()

        with col4:

            if st.button(
                "🗑️ Hapus Keranjang",
                use_container_width=True
            ):

                pesanan.kosongkan()
                st.session_state.checkout = False
                st.rerun()

    else:
        st.info("Keranjang pesanan masih kosong.")

    if st.session_state.checkout:

        st.success(
            "🎉 Pesanan berhasil dibuat! Terima kasih."
        )

        st.info(
            "Smart Home otomatis mengaktifkan lampu dan AC."
        )


# ==========================================
# 16. SMART HOME CONTROL
# ==========================================

elif halaman == "Smart Home":

    st.title("🏠 Smart Home Control")

    st.write("Kontrol perangkat ruang makan pintar.")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            <div class="device-card">
                <div class="device-icon">💡</div>
                <h3>Lampu Ruang Makan</h3>
                <p>Kontrol pencahayaan ruangan.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("💡 Nyalakan Lampu", use_container_width=True):
            lampu.aktifkan()
            st.session_state.lampu_status = True
            st.success(lampu.operasikan())

        if st.button("Matikan Lampu", use_container_width=True):
            lampu.matikan()
            st.session_state.lampu_status = False
            st.warning(lampu.operasikan())

        st.write(
            "Status:",
            "🟢 ON" if lampu.status else "🔴 OFF"
        )

    with col2:

        st.markdown(
            """
            <div class="device-card">
                <div class="device-icon">❄️</div>
                <h3>AC Ruang Makan</h3>
                <p>Kontrol suhu ruangan.</p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if st.button("❄️ Nyalakan AC", use_container_width=True):
            ac.aktifkan()
            st.session_state.ac_status = True
            st.success(ac.operasikan())

        if st.button("Matikan AC", use_container_width=True):
            ac.matikan()
            st.session_state.ac_status = False
            st.warning(ac.operasikan())

        st.write(
            "Status:",
            "🟢 ON" if ac.status else "🔴 OFF"
        )

    st.divider()

    if st.button(
        "🔴 Matikan Semua Perangkat",
        use_container_width=True
    ):

        lampu.matikan()
        ac.matikan()

        st.session_state.lampu_status = False
        st.session_state.ac_status = False

        st.success("Semua perangkat berhasil dimatikan!")


# ==========================================
# 17. RIWAYAT TRANSAKSI
# ==========================================

elif halaman == "Riwayat Transaksi":

    st.title("📋 Riwayat Transaksi")

    if st.session_state.riwayat:

        for transaksi in reversed(st.session_state.riwayat):

            with st.container(border=True):

                st.subheader(
                    f"Pesanan #{transaksi['nomor']}"
                )

                st.write(
                    f"Jumlah item: {transaksi['jumlah']}"
                )

                st.write(
                    f"Total pembayaran: {rupiah(transaksi['total'])}"
                )

                st.success("Transaksi berhasil")

    else:
        st.info("Belum ada riwayat transaksi.")


# ==========================================
# 18. FOOTER
# ==========================================

st.divider()

st.markdown(
    """
    <div class="footer">
        🍔 <b>SMART FOOD ORDER SYSTEM</b>
        <br>
        Python OOP | Streamlit | Modern CSS
        <br>
        Smart Food, Smart Home, Smart Living.
    </div>
    """,
    unsafe_allow_html=True
)
