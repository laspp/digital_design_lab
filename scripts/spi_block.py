"""Generate img/spi_block.png (block diagram of the OBI SPI peripheral)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

fig, ax = plt.subplots(figsize=(13.5, 6))
ax.set_xlim(-11, 136); ax.set_ylim(0, 54); ax.axis("off")

def box(x, y, w, h, title, body, fc, ec, fs=9.5):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=1.2", fc=fc, ec=ec, lw=1.8))
    ax.text(x + w/2, y + (h - 2.2 if body else h/2), title, ha="center", va="center", fontsize=10.5, fontweight="bold")
    ax.text(x + w/2, y + (h - 4)/2, body, ha="center", va="center", fontsize=fs, linespacing=1.5)

def arrow(p, q, both=False):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="<|-|>" if both else "-|>", mutation_scale=14,
                 lw=1.6, color="black", shrinkA=0, shrinkB=0))

def lab(x, y, t, fs=8.5, ha="center"):
    ax.text(x, y, t, ha=ha, va="center", fontsize=fs, linespacing=1.3,
            bbox=dict(fc="white", ec="none", pad=0.8))

# SPI peripheral outline
ax.add_patch(Rectangle((16, 2), 98, 50, fc="#f7f7f7", ec="#555555", lw=1.5, ls="--"))
ax.text(17.5, 49.5, "spi (OBI slave)", fontsize=11.5, fontweight="bold", va="center")

# crossbar side
box(0, 12, 10, 28, "OBI\ncrossbar", "", "#fff2cc", "#b8962e")
# interface
box(20, 8, 27, 38, "OBI slave\ninterface",
    "Gnt = 1\nAccept = Req & Gnt\nWeQ, AddrQ captured\non Accept\nRvalid = Accept\ndelayed by 1\n\nwrite decode\nread mux", "#d9ead3", "#4f8a3b")
# registers
box(72, 34, 28, 14, "Registers", "DIV[15:0]        CS[0]", "#cfe2f3", "#3d6fa5")
# one-word buffers (copies of interface_circuit)
box(53, 19, 13, 9, "txbuf", "1 word", "#fce5cd", "#b8782e", fs=8.5)
box(53, 6, 13, 9, "rxbuf", "1 word", "#fce5cd", "#b8782e", fs=8.5)
# engine
box(72, 4, 28, 26, "SPI engine", "FSM: IDLE / LOW / HIGH\nCnt, Bit counters\nTxShift, RxShift", "#cfe2f3", "#3d6fa5")

# pins
def pin(y, t):
    ax.add_patch(FancyBboxPatch((122, y - 2.4), 12, 4.8, boxstyle="round,pad=0,rounding_size=0.8", fc="#f4cccc", ec="#a64d4d", lw=1.6))
    ax.text(128, y, t, ha="center", va="center", fontsize=10)
pin(40, "CSN"); pin(26, "SCLK"); pin(18, "MOSI"); pin(9.5, "MISO")

# crossbar <-> interface
arrow((9, 32), (20, 32)); lab(14.5, 35.5, "Req, Addr,\nWe, Be, Wdata")
arrow((20, 18), (9, 18)); lab(14.5, 14.5, "Gnt, Rvalid,\nRdata")
# interface <-> registers
arrow((47, 44), (72, 44)); lab(59.5, 46.6, "write enable, Wdata")
arrow((72, 39), (47, 39)); lab(59.5, 36.3, "DIV, CS (read-back)")
# interface <-> buffers
arrow((47, 25.5), (53, 25.5)); lab(50, 31, "write\nDATA", fs=7.5)
arrow((53, 10.5), (47, 10.5)); lab(50, 4.2, "read\nDATA", fs=7.5)
# buffers <-> engine
arrow((66, 23.5), (72, 23.5)); lab(69, 26.8, "byte,\nStart", fs=7.5)
arrow((72, 10.5), (66, 10.5)); lab(69, 14.2, "byte,\nDone", fs=7.5)
# registers -> engine
arrow((86, 34), (86, 30)); lab(92.5, 32, "DIV")
# registers -> CSN pin
arrow((100, 40), (122, 40)); lab(111, 42.6, "CSN = ~CS")
# engine -> pins
arrow((100, 26), (122, 26)); lab(111, 28.4, "SCLK")
arrow((100, 18), (122, 18)); lab(111, 20.4, "MOSI")
# MISO pin -> engine
arrow((122, 9.5), (100, 9.5)); lab(111, 12.2, "MISO")

fig.savefig("img/spi_block.png", dpi=200, bbox_inches="tight", facecolor="white")
