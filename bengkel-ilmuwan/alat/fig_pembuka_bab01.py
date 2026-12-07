"""Gambar Pembuka dan Bab 1 Bengkel Ilmuwan Jilid 1. Jalankan: python3 alat/fig_pembuka_bab01.py"""
import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter
from matplotlib.patches import FancyArrowPatch, Arc
from scipy.special import ellipk
import os

TUA, BIRU, MUDA, JINGGA, JTUA, HIJAU = "#0e2748", "#1b75bc", "#7fc0f0", "#f0a060", "#b5541c", "#1a8a6a"
plt.rcParams.update({"font.family": "Liberation Sans", "font.size": 10, "axes.edgecolor": TUA,
                     "axes.labelcolor": TUA, "xtick.color": TUA, "ytick.color": TUA, "savefig.dpi": 220})
KOMA = FuncFormatter(lambda v, p: (f"{v:g}").replace(".", ","))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def simpan(fig, bab, nama):
    d = os.path.join(ROOT, bab, "fig"); os.makedirs(d, exist_ok=True)
    fig.savefig(os.path.join(d, nama), bbox_inches="tight", facecolor="white"); plt.close(fig)

def koma(ax):
    ax.xaxis.set_major_formatter(KOMA); ax.yaxis.set_major_formatter(KOMA)

# ---------- Pembuka: tali ----------
A, lam, f = 3.0, 0.80, 2.0          # cm, m, Hz
T, v, k, w = 1 / f, lam * f, 2 * np.pi / lam, 2 * np.pi * f
xP = 0.20
x = np.linspace(0, 1.6, 600)
fig, axs = plt.subplots(3, 1, figsize=(7.2, 5.4), sharex=True)
for ax, (t, lab) in zip(axs, [(0, "t = 0"), (T / 4, "t = T/4 = 0,125 s"), (T / 2, "t = T/2 = 0,25 s")]):
    y = A * np.sin(k * x - w * t + np.pi / 2 - k * 0)  # puncak di x = 0,20 m saat t = 0? lihat di bawah
    y = A * np.cos(k * (x - xP) - w * t)              # puncak di xP saat t = 0
    ax.axhline(0, color=MUDA, lw=0.8, ls="--")
    ax.plot(x, y, color=BIRU, lw=2.2)
    yP = A * np.cos(k * (xP - xP) - w * t)
    ax.plot([xP], [yP], "o", color=JTUA, ms=8, zorder=5)
    ax.annotate("P", (xP, yP), xytext=(xP - 0.10, yP + (0.4 if yP >= 0 else -1.4)), color=JTUA, fontweight="bold")
    xc = xP + v * t                                      # puncak yang diikuti
    ax.plot([xc], [A], marker="v", color=HIJAU, ms=9, zorder=6)
    ax.annotate("puncak yang diikuti", (xc, A), xytext=(xc + 0.06, A + 0.4), color=HIJAU, fontsize=9)
    ax.axvline(xP, color=JTUA, lw=0.6, ls=":")
    ax.set_ylim(-4.6, 5.4); ax.set_ylabel("y (cm)"); ax.text(1.58, 3.6, lab, ha="right", color=TUA, fontsize=9)
    koma(ax)
axs[-1].set_xlabel("posisi sepanjang tali, x (m)")
axs[-1].annotate("", xy=(xP + v * T / 2, 3.9), xytext=(xP, 3.9), arrowprops=dict(arrowstyle="->", color=HIJAU, lw=1.5))
axs[-1].text(xP + 0.2, 4.1, "puncak maju 0,40 m", ha="center", va="bottom", color=HIJAU, fontsize=8.5)
simpan(fig, "pembuka", "p1-tali.png")

tt = np.linspace(0, 1.0, 400)
fig, ax = plt.subplots(figsize=(7.2, 2.4))
ax.axhline(0, color=MUDA, lw=0.8, ls="--")
ax.plot(tt, A * np.cos(w * tt), color=JTUA, lw=2)
for tm, nm in [(0, "a"), (T / 4, "b"), (T / 2, "c")]:
    ax.plot([tm], [A * np.cos(w * tm)], "o", color=TUA, ms=5); ax.annotate(f"({nm})", (tm, A * np.cos(w * tm)), xytext=(tm + 0.012, A * np.cos(w * tm) + 0.6), fontsize=8.5, color=TUA)
ax.annotate("", xy=(0.5, -3.9), xytext=(0, -3.9), arrowprops=dict(arrowstyle="<->", color=TUA))
ax.text(0.25, -3.6, "satu periode T = 0,5 s", ha="center", fontsize=8.5, color=TUA)
ax.set_ylim(-4.6, 4.6); ax.set_xlabel("waktu, t (s)"); ax.set_ylabel("y titik P (cm)"); koma(ax)
simpan(fig, "pembuka", "p2-titikP.png")

# ---------- Bab 1 ----------
# 1.1 bandul dan pegas
fig, (a1, a2) = plt.subplots(1, 2, figsize=(7.4, 3.4), gridspec_kw={"width_ratios": [1, 1.25]})
L, th = 2.6, np.radians(25)
a1.plot([-0.9, 0.9], [0, 0], color=TUA, lw=3)
a1.plot([0, 0], [0, -L - 0.4], color=MUDA, lw=0.8, ls="--")
for s, nm, al in [(-1, "A", 0.35), (0, "O", 0.35), (1, "B", 1.0)]:
    xb, yb = L * np.sin(s * th), -L * np.cos(s * th)
    a1.plot([0, xb], [0, yb], color=TUA, lw=1.2, alpha=al)
    a1.add_patch(plt.Circle((xb, yb), 0.17, color=BIRU, alpha=al, zorder=4))
    a1.text(xb, yb - 0.42, nm, ha="center", fontweight="bold", color=TUA)
a1.add_patch(Arc((0, 0), 1.6, 1.6, theta1=-90, theta2=-90 + 25, color=JTUA, lw=1.4))
a1.text(0.16, -1.05, "θ", color=JTUA, fontsize=12)
a1.add_patch(Arc((0, 0), 2 * L, 2 * L, theta1=-90 - 25, theta2=-90 + 25, color=HIJAU, lw=1.0, ls="--"))
a1.text(-0.95, -1.35, "L", color=TUA, fontsize=11)
a1.text(0.55, -3.25, "busur s", color=HIJAU, fontsize=9)
a1.set_xlim(-1.6, 1.6); a1.set_ylim(-3.5, 0.3); a1.set_aspect("equal"); a1.axis("off")
a1.set_title("(a) bandul sederhana", fontsize=10, color=TUA)
# pegas
a2.plot([0, 0], [-0.4, 0.9], color=TUA, lw=4)
xe, xb = 2.2, 2.2 + 0.7
n = 14; xs = np.linspace(0.05, xb - 0.35, 2 * n + 1); ys = 0.25 + 0.18 * np.array([0 if i in (0, 2 * n) else (1 if i % 2 else -1) for i in range(2 * n + 1)])
a2.plot(xs, ys, color=TUA, lw=1.2)
a2.add_patch(plt.Rectangle((xb - 0.35, 0.0), 0.7, 0.5, color=BIRU))
a2.plot([0, 4.6], [-0.02, -0.02], color=TUA, lw=1)
for xx, nm in [(xe - 0.7, "−A"), (xe, "O"), (xe + 0.7, "+A")]:
    a2.plot([xx, xx], [-0.25, 0.75], color=JTUA if nm != "O" else HIJAU, lw=0.9, ls="--")
    a2.text(xx, -0.5, nm, ha="center", color=TUA, fontsize=9)
a2.annotate("", xy=(xb + 0.45, 0.85), xytext=(xe, 0.85), arrowprops=dict(arrowstyle="->", color=JTUA, lw=1.4))
a2.text((xe + xb + 0.45) / 2, 0.95, "simpangan x", ha="center", color=JTUA, fontsize=9)
a2.text(4.5, 0.05, "x", color=TUA, fontsize=10)
a2.set_xlim(-0.2, 4.7); a2.set_ylim(-0.8, 1.3); a2.set_aspect("equal"); a2.axis("off")
a2.set_title("(b) balok pada pegas, lantai licin", fontsize=10, color=TUA)
simpan(fig, "bab01", "1-1-bandul-pegas.png")

# 1.2 film satu getaran penuh
fig, axs = plt.subplots(1, 9, figsize=(9.0, 2.6))
th0 = np.radians(25); L = 1.0
for i, ax in enumerate(axs):
    ph = 2 * np.pi * i / 8
    th_ = -th0 * np.cos(ph); om = th0 * np.sin(ph)          # mulai di A (kiri)
    xb, yb = L * np.sin(th_), -L * np.cos(th_)
    ax.plot([-0.45, 0.45], [0, 0], color=TUA, lw=2); ax.plot([0, 0], [0, -1.1], color=MUDA, lw=0.6, ls="--")
    ax.plot([0, xb], [0, yb], color=TUA, lw=1)
    ax.add_patch(plt.Circle((xb, yb), 0.09, color=BIRU, zorder=4))
    if abs(om) > 1e-6:
        ax.annotate("", xy=(xb + 0.9 * om, yb), xytext=(xb, yb), arrowprops=dict(arrowstyle="->", color=JTUA, lw=1.3))
    lbl = ["0", "T/8", "T/4", "3T/8", "T/2", "5T/8", "3T/4", "7T/8", "T"][i]
    ax.set_title(f"t = {lbl}", fontsize=8.5, color=TUA)
    note = {0: "di A\ndiam", 2: "lewat O\nke kanan", 4: "di B\ndiam", 6: "lewat O\nke kiri", 8: "di A lagi,\ndiam lagi"}.get(i, "")
    ax.text(0, -1.45, note, ha="center", va="top", fontsize=7.8, color=TUA)
    ax.set_xlim(-0.55, 0.55); ax.set_ylim(-1.9, 0.1); ax.set_aspect("equal"); ax.axis("off")
simpan(fig, "bab01", "1-2-film-satu-getaran.png")

# 1.3 grafik x-t
A1, T1 = 5.0, 2.0
t = np.linspace(0, 4.2, 500); xg = A1 * np.cos(2 * np.pi * t / T1)
fig, ax = plt.subplots(figsize=(7.2, 3.0))
ax.axhline(0, color=MUDA, lw=0.8, ls="--"); ax.plot(t, xg, color=BIRU, lw=2.2)
tP = T1 / 6; tQ = T1 - T1 / 6
for tm, nm, c in [(tP, "P", JTUA), (tQ, "Q", HIJAU)]:
    xm = A1 * np.cos(2 * np.pi * tm / T1); sl = -A1 * 2 * np.pi / T1 * np.sin(2 * np.pi * tm / T1)
    dt = 0.28; ax.plot([tm - dt, tm + dt], [xm - sl * dt, xm + sl * dt], color=c, lw=1.6)
    ax.plot([tm], [xm], "o", color=c, ms=7, zorder=5); ax.text(tm + 0.04, xm + 0.7, nm, color=c, fontweight="bold")
ax.annotate("", xy=(T1, 6.3), xytext=(0, 6.3), arrowprops=dict(arrowstyle="<->", color=TUA)); ax.text(T1 / 2, 6.6, "periode T", ha="center", color=TUA, fontsize=9)
ax.annotate("", xy=(3.0, A1), xytext=(3.0, 0), arrowprops=dict(arrowstyle="<->", color=JTUA)); ax.text(3.05, 2.2, "amplitudo A", color=JTUA, fontsize=9)
ax.set_xlim(0, 4.2); ax.set_ylim(-6.2, 7.6); ax.set_xlabel("waktu, t (s)"); ax.set_ylabel("simpangan, x (cm)"); koma(ax)
simpan(fig, "bab01", "1-3-grafik-xt.png")

# 1.4 periode vs amplitudo
g = 9.81; Lb = 1.0; T0 = 2 * np.pi * np.sqrt(Lb / g)
deg = np.linspace(0.5, 90, 300); Tex = 4 * np.sqrt(Lb / g) * ellipk(np.sin(np.radians(deg) / 2) ** 2)
fig, ax = plt.subplots(figsize=(6.6, 3.0))
ax.plot(deg, Tex, color=BIRU, lw=2.2, label="periode terukur (hitungan tanpa pendekatan)")
ax.axhline(T0, color=JTUA, ls="--", lw=1.3, label="2π√(L/g) = 2,006 s (model sudut kecil, Bab 2)")
ax.axvspan(0, 15, color=MUDA, alpha=0.25); ax.text(1.5, 2.30, "sudut kecil:\nselisih < 0,5 %", fontsize=8.5, color=TUA)
ax.plot([90], [Tex[-1]], "o", color=HIJAU); ax.annotate("90°: 2,368 s\n(rasio 1,18; Huygens: 34 : 29 ≈ 1,17)", (90, Tex[-1]), xytext=(38, 2.33), fontsize=8.5, color=HIJAU, arrowprops=dict(arrowstyle="->", color=HIJAU))
ax.set_xlim(0, 92); ax.set_ylim(1.95, 2.42); ax.set_xlabel("amplitudo sudut, θ₀ (derajat)"); ax.set_ylabel("periode, T (s)")
ax.legend(fontsize=8, loc="lower left", bbox_to_anchor=(0.2, 0.42), frameon=False); koma(ax)
simpan(fig, "bab01", "1-4-periode-amplitudo.png")

# 1.5 beda fase
t = np.linspace(0, 4, 400)
fig, axs = plt.subplots(1, 3, figsize=(8.2, 2.4), sharey=True)
for ax, (dph, ttl) in zip(axs, [(0, "sefase (Δφ = 0)"), (np.pi / 2, "beda seperempat siklus (Δφ = π/2)"), (np.pi, "berlawanan fase (Δφ = π)")]):
    ax.axhline(0, color=MUDA, lw=0.7, ls="--")
    ax.plot(t, np.cos(np.pi * t), color=BIRU, lw=2, label="bandul 1")
    ax.plot(t, np.cos(np.pi * t - dph), color=JTUA, lw=2, ls=(0, (5, 2)), label="bandul 2")
    ax.set_title(ttl, fontsize=8.8, color=TUA); ax.set_xlabel("t (s)"); koma(ax)
axs[0].set_ylabel("x / A"); axs[0].legend(fontsize=7.5, loc="lower left", frameon=False)
simpan(fig, "bab01", "1-5-beda-fase.png")
print("selesai")
