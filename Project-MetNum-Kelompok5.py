"""
Kelompok 5 Metode Numerik
FIRLI SYAWALA					(L0325025)
TYASASTRI HNING KURNIASIH		(L0325034)
NIRINA ARIFTIYANTI				(L0325041)
ALIVIA LAILATUNIKMAH 			 (L0325044) 

Pemodelan pertumbuhan penduduk Jawa Tengah dengan PDB
    dP/dt = r*P,  P(0) = 36.516.035,  r = 0,00924,  h = 1
Metode: Euler, Heun, Runge-Kutta orde 4 (RK4)

Bagian 1 : 2020-2025 -> tabel perhitungan tiap metode,
           lalu tabel galat terhadap data empiris (terpisah)
           beserta rata-rata galat 2021-2025 tiap metode,
           dan tabel pertambahan jiwa per tahun
Bagian 2 : 2026-2030 -> tabel perhitungan prediksi tiap metode
           (nilai awal = P2025 empiris) dan pertambahan jiwa per tahun

Setiap tabel perhitungan memuat kolom jumlah jiwa dibulatkan.
Galat dan pertambahan dihitung dari nilai jiwa yang sudah dibulatkan.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ======================================================================
#  METODE NUMERIK
# ======================================================================
def euler_method(f, t0, P0, h, N):
    P = np.zeros(N + 1)
    t = np.zeros(N + 1)
    P[0], t[0] = P0, t0
    for i in range(N):
        P[i + 1] = P[i] + h * f(t[i], P[i])
        t[i + 1] = t[i] + h
    return P, t


def heun_method(f, t0, P0, h, N):
    P = np.zeros(N + 1)
    t = np.zeros(N + 1)
    K1 = np.zeros(N)
    K2 = np.zeros(N)
    P[0], t[0] = P0, t0
    for i in range(N):
        K1[i] = f(t[i], P[i])
        K2[i] = f(t[i] + h, P[i] + h * K1[i])
        P[i + 1] = P[i] + (h / 2) * (K1[i] + K2[i])
        t[i + 1] = t[i] + h
    return P, t, K1, K2


def rk4_method(f, t0, P0, h, N):
    P = np.zeros(N + 1)
    t = np.zeros(N + 1)
    K1, K2, K3, K4 = (np.zeros(N) for _ in range(4))
    P[0], t[0] = P0, t0
    for i in range(N):
        K1[i] = f(t[i], P[i])
        K2[i] = f(t[i] + h / 2, P[i] + (h / 2) * K1[i])
        K3[i] = f(t[i] + h / 2, P[i] + (h / 2) * K2[i])
        K4[i] = f(t[i] + h, P[i] + h * K3[i])
        P[i + 1] = P[i] + (h / 6) * (K1[i] + 2 * K2[i] + 2 * K3[i] + K4[i])
        t[i + 1] = t[i] + h
    return P, t, K1, K2, K3, K4


# ======================================================================
#  FUNGSI BANTU
# ======================================================================
def bulat(x):
    """Pembulatan ke jiwa (setengah ke atas, seperti round di MATLAB)."""
    return np.floor(np.asarray(x, dtype=float) + 0.5)


def garis(c):
    print(c * 100)


def aman(fn):
    """Bungkus fungsi format agar teks (mis. 'Rata-rata', '-') tidak error."""
    return lambda x: x if isinstance(x, str) else fn(x)


F_INT = aman(lambda x: f"{int(round(x))}")
F_10 = aman(lambda x: f"{x:.10f}")
F_12 = aman(lambda x: f"{x:.12f}")
F_PCT = aman(lambda x: f"{x:.10f}%")
# bilangan bulat tampil tanpa koma, rata-rata tampil 2 desimal
F_AUTO = aman(lambda x: f"{int(x)}" if float(x).is_integer() else f"{x:.2f}")


def ribuan(v):
    """Format angka ala Indonesia: 36.516.035"""
    return f"{v:,.0f}".replace(",", ".")


def tampil(judul, df, fmt):
    print(f"\n{judul}")
    try:
        from IPython import get_ipython
        from IPython.display import display
        dalam_notebook = get_ipython() is not None
    except ImportError:
        dalam_notebook = False

    if dalam_notebook:
        styler = df.style.format(fmt)
        try:
            styler = styler.hide(axis="index")
        except AttributeError:
            styler = styler.hide_index()
        styler = (styler
                  .set_properties(**{"text-align": "right"})
                  .set_table_styles([{"selector": "th",
                                      "props": [("text-align", "right")]}]))
        display(styler)
    else:
        print(df.to_string(index=False, formatters=fmt, justify="right"))


def tabel_euler(judul, t, P, tampil_tahun):
    d = {"i": np.arange(len(t))}
    if tampil_tahun:
        d["Tahun"] = 2020 + t
    d["t_i"] = t
    d["P_i"] = P
    d["P_i (bulat)"] = bulat(P)
    fmt = {"i": F_INT, "Tahun": F_INT, "t_i": F_INT,
           "P_i": F_10, "P_i (bulat)": F_INT}
    tampil(judul, pd.DataFrame(d), fmt)


def tabel_heun(judul, t, k1, k2, P, tampil_tahun):
    n = len(k1)
    d = {"i": np.arange(n)}
    if tampil_tahun:
        d["Tahun"] = 2020 + t[1:]
    d["t_i"] = t[:n]
    d["k1"] = k1
    d["k2"] = k2
    d["P_(i+1)"] = P[1:]
    d["P_(i+1) (bulat)"] = bulat(P[1:])
    fmt = {"i": F_INT, "Tahun": F_INT, "t_i": F_INT, "k1": F_10, "k2": F_10,
           "P_(i+1)": F_10, "P_(i+1) (bulat)": F_INT}
    tampil(judul, pd.DataFrame(d), fmt)


def tabel_rk4(judul, t, k1, k2, k3, k4, P, tampil_tahun):
    n = len(k1)
    d = {"i": np.arange(n)}
    if tampil_tahun:
        d["Tahun"] = 2020 + t[1:]
    d["t_i"] = t[:n]
    d["k1"], d["k2"], d["k3"], d["k4"] = k1, k2, k3, k4
    d["P_(i+1)"] = P[1:]
    d["P_(i+1) (bulat)"] = bulat(P[1:])
    fmt = {"i": F_INT, "Tahun": F_INT, "t_i": F_INT,
           "k1": F_10, "k2": F_10, "k3": F_10, "k4": F_10,
           "P_(i+1)": F_10, "P_(i+1) (bulat)": F_INT}
    tampil(judul, pd.DataFrame(d), fmt)


def tabel_galat_empiris(judul, tahun, P_emp, P_num):
    """Galat terhadap data empiris 2021-2025 + baris rata-rata."""
    P_emp, P_num, tahun = P_emp[1:], P_num[1:], tahun[1:]
    gal_abs = np.abs(P_emp - P_num)
    gal_rel = gal_abs / np.abs(P_emp)
    gal_per = gal_rel * 100

    df = pd.DataFrame({
        "Tahun": list(tahun) + ["Rata-rata"],
        "P empiris": list(P_emp) + ["-"],
        "P numerik (bulat)": list(P_num) + ["-"],
        "Galat absolut": list(gal_abs) + [gal_abs.mean()],
        "Galat relatif": list(gal_rel) + [gal_rel.mean()],
        "Galat (%)": list(gal_per) + [gal_per.mean()],
    }, dtype=object)
    fmt = {"Tahun": F_INT, "P empiris": F_INT, "P numerik (bulat)": F_INT,
           "Galat absolut": F_AUTO, "Galat relatif": F_12, "Galat (%)": F_PCT}
    tampil(judul, df, fmt)
    return gal_abs, gal_per


def tabel_pertambahan(judul, tahun, data):
    """Pertambahan jiwa per tahun = P_tahun - P_(tahun-1), dari nilai dibulatkan.
    tahun : array tahun, termasuk tahun dasar (awal)
    data  : dict {nama: array nilai P, panjang sama dengan tahun}"""
    th = np.asarray(tahun)[1:].astype(int)
    d = {"Tahun": list(th) + ["Rata-rata"]}
    for nama, P in data.items():
        tam = np.diff(bulat(P))
        d[nama] = list(tam) + [tam.mean()]
    df = pd.DataFrame(d, dtype=object)
    fmt = {"Tahun": F_INT}
    fmt.update({nama: F_AUTO for nama in data})
    tampil(judul, df, fmt)


# ======================================================================
#  GRAFIK
# ======================================================================
def gaya_garis(nama):
    """Gaya berlapis: RK4 paling tebal di bawah, Euler paling tipis di atas."""
    return {
        "RK4":   dict(color="tab:red", marker="o", ls="-", lw=8, ms=20,
                      mfc="none", mew=2, alpha=0.40, zorder=2),
        "Heun":  dict(color="tab:green", marker="^", ls="--", lw=3, ms=12,
                      mfc="none", mew=2, zorder=3),
        "Euler": dict(color="tab:blue", marker="s", ls="-", lw=1.4, ms=6,
                      zorder=4),
    }[nama]


def gambar_gabungan(ax, tahun, P_emp, hasil):
    """Semua metode dalam satu axes."""
    if P_emp is not None:
        ax.plot(tahun, P_emp, "ko-", lw=1.6, ms=6, zorder=5, label="Empiris (BPS)")
    for nama, P in hasil.items():
        ax.plot(tahun, P, label=nama, **gaya_garis(nama))

    ax.ticklabel_format(axis="y", useOffset=False, style="plain")
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: ribuan(v)))
    ax.margins(y=0.12)
    ax.set_xticks(tahun)
    ax.set_xlabel("Tahun")
    ax.set_ylabel("Penduduk (jiwa)")
    ax.grid(True, alpha=0.4)
    ax.legend(loc="upper left")


def grafik_validasi(tahun, P_emp, hasil, galat_abs):
    """Empiris vs semua metode (satu grafik) + galat absolut."""
    fig, ax = plt.subplots(figsize=(10, 6), num="Numerik vs Empiris")
    gambar_gabungan(ax, tahun, P_emp, hasil)
    ax.set_title("Penduduk Jawa Tengah 2020-2025: Empiris vs Numerik",
                 fontsize=13, fontweight="bold")
    fig.tight_layout()

    # Galat absolut per tahun (batang berkelompok) + garis rata-rata
    fig2, ax2 = plt.subplots(figsize=(10, 5.5), num="Galat Absolut")
    warna = {"Euler": "tab:blue", "Heun": "tab:green", "RK4": "tab:red"}
    th = tahun[1:]
    lebar = 0.26
    for k, (nama, g) in enumerate(galat_abs.items()):
        c = warna[nama]
        x = np.arange(len(th)) + (k - 1) * lebar
        bars = ax2.bar(x, g, lebar, color=c,
                       label=f"{nama} (rata-rata {ribuan(g.mean())})")
        for b, v in zip(bars, g):
            ax2.text(b.get_x() + b.get_width() / 2, v, ribuan(v),
                     ha="center", va="bottom", fontsize=7, rotation=90)
        ax2.axhline(g.mean(), color=c, ls="--", lw=1)
    ax2.set_xticks(np.arange(len(th)))
    ax2.set_xticklabels(th)
    ax2.set_xlabel("Tahun")
    ax2.set_ylabel("Galat absolut (jiwa)")
    ax2.set_title("Galat Absolut terhadap Data Empiris, 2021-2025\n")
    ax2.grid(True, axis="y", alpha=0.4)
    ax2.margins(y=0.15)
    ax2.legend(loc="upper left")
    fig2.tight_layout()


def grafik_prediksi(tahun, hasil):
    """Prediksi 2025-2030: semua metode dalam satu grafik."""
    fig, ax = plt.subplots(figsize=(10, 6), num="Prediksi 2026-2030")
    gambar_gabungan(ax, tahun, None, hasil)
    ax.set_title("Prediksi Penduduk Jawa Tengah 2026-2030 (awal = P2025 empiris)",
                 fontsize=13, fontweight="bold")
    fig.tight_layout()


def grafik_batang_prediksi(tahun, hasil):
    """Prediksi 2026-2030: batang berkelompok per metode (2025 tidak ikut)."""
    warna = {"Euler": "tab:blue", "Heun": "tab:green", "RK4": "tab:red"}
    th = np.asarray(tahun)[1:].astype(int)          # 2026-2030
    nilai = {n: bulat(P)[1:] for n, P in hasil.items()}

    fig, ax = plt.subplots(figsize=(12, 6.5), num="Prediksi Batang 2026-2030")
    lebar = 0.26
    for k, nama in enumerate(["Euler", "Heun", "RK4"]):
        v = nilai[nama]
        x = np.arange(len(th)) + (k - 1) * lebar
        bars = ax.bar(x, v, lebar, color=warna[nama], edgecolor="black",
                      lw=0.6, label=nama)
        for b, y in zip(bars, v):
            ax.text(b.get_x() + b.get_width() / 2, y, ribuan(y),
                    ha="center", va="bottom", fontsize=7.5, rotation=90)

    # sumbu-y dipotong agar selisih antarmetode terlihat
    semua = np.concatenate(list(nilai.values()))
    ax.set_ylim(semua.min() * 0.985, semua.max() * 1.02)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda v, _: ribuan(v)))
    ax.set_xticks(np.arange(len(th)))
    ax.set_xticklabels(th)
    ax.set_xlabel("Tahun")
    ax.set_ylabel("Penduduk (jiwa)")
    ax.set_title("Prediksi Penduduk Jawa Tengah 2026-2030 (grafik batang)\n",
                 fontsize=13, fontweight="bold")
    ax.grid(True, axis="y", alpha=0.4)
    ax.legend(loc="upper left")
    fig.tight_layout()


# ======================================================================
#  MAIN
# ======================================================================
def main():
    r = 0.00924
    f = lambda t, P: r * P
    h = 1
    t0 = 0
    P0 = 36516035

    tahun_model = np.arange(2020, 2026)

    P_emp = np.array([36516035, 36742501, 37032410,
                      37540962, 37892283, 38233930], dtype=float)

    dasar = "dari nilai jiwa yang dibulatkan"

    # ---------------- BAGIAN 1 ----------------
    N1 = 5
    P_eu, t_eu = euler_method(f, t0, P0, h, N1)
    P_he, t_he, he_k1, he_k2 = heun_method(f, t0, P0, h, N1)
    P_rk, t_rk, rk_k1, rk_k2, rk_k3, rk_k4 = rk4_method(f, t0, P0, h, N1)

    garis("=")
    print(f" BAGIAN 1: PERHITUNGAN NUMERIK 2020-2025  (P0 = {P0} jiwa, r = {r:.5f}, h = {h})")
    garis("=")

    tabel_euler("Tabel 1.1  Perhitungan Metode Euler", t_eu, P_eu, False)
    tabel_heun("Tabel 1.2  Perhitungan Metode Heun", t_he, he_k1, he_k2, P_he, False)
    tabel_rk4("Tabel 1.3  Perhitungan Metode Runge-Kutta Orde 4",
              t_rk, rk_k1, rk_k2, rk_k3, rk_k4, P_rk, False)

    print()
    garis("-")
    print(f" GALAT HASIL NUMERIK TERHADAP DATA EMPIRIS (BPS), {dasar}")
    garis("-")
    ga_eu, _ = tabel_galat_empiris("Tabel 1.4  Galat Metode Euler", tahun_model,
                                   P_emp, bulat(P_eu))
    ga_he, _ = tabel_galat_empiris("Tabel 1.5  Galat Metode Heun", tahun_model,
                                   P_emp, bulat(P_he))
    ga_rk, _ = tabel_galat_empiris("Tabel 1.6  Galat Metode Runge-Kutta Orde 4",
                                   tahun_model, P_emp, bulat(P_rk))

    print()
    garis("-")
    print(" PERTAMBAHAN JIWA PER TAHUN, 2021-2025 (dari nilai jiwa yang dibulatkan)")
    garis("-")
    tabel_pertambahan("Tabel 1.7  Pertambahan Jiwa per Tahun", tahun_model,
                      {"Empiris": P_emp, "Euler": P_eu,
                       "Heun": P_he, "RK4": P_rk})

    # ---------------- BAGIAN 2 ----------------
    P2025 = P_emp[-1]
    t5 = 5
    N2 = 5

    Pp_eu, tp_eu = euler_method(f, t5, P2025, h, N2)
    Pp_he, tp_he, hp_k1, hp_k2 = heun_method(f, t5, P2025, h, N2)
    Pp_rk, tp_rk, rp_k1, rp_k2, rp_k3, rp_k4 = rk4_method(f, t5, P2025, h, N2)

    print()
    garis("=")
    print(f" BAGIAN 2: PREDIKSI 2026-2030  (P2025 empiris = {int(P2025)} jiwa, r = {r:.5f}, h = {h})")
    garis("=")

    tabel_rk4("Tabel 2.1  Prediksi Metode Runge-Kutta Orde 4 (metode utama)",
              tp_rk, rp_k1, rp_k2, rp_k3, rp_k4, Pp_rk, True)
    tabel_euler("Tabel 2.2  Prediksi Metode Euler", tp_eu, Pp_eu, True)
    tabel_heun("Tabel 2.3  Prediksi Metode Heun", tp_he, hp_k1, hp_k2, Pp_he, True)

    print()
    garis("-")
    print(" PERTAMBAHAN JIWA PER TAHUN, 2026-2030 (dari nilai jiwa yang dibulatkan)")
    garis("-")
    tabel_pertambahan("Tabel 2.4  Pertambahan Jiwa per Tahun (Prediksi)",
                      2020 + tp_rk,
                      {"Euler": Pp_eu, "Heun": Pp_he, "RK4": Pp_rk})

    # ---------------- GRAFIK ----------------
    grafik_validasi(tahun_model, P_emp,
                    {"Euler": P_eu, "Heun": P_he, "RK4": P_rk},
                    {"Euler": ga_eu, "Heun": ga_he, "RK4": ga_rk})

    grafik_prediksi(2020 + tp_rk,
                    {"RK4": Pp_rk, "Euler": Pp_eu, "Heun": Pp_he})

    grafik_batang_prediksi(2020 + tp_rk,
                           {"RK4": Pp_rk, "Euler": Pp_eu, "Heun": Pp_he})

    plt.show()


if __name__ == "__main__":
    main()