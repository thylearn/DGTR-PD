import matplotlib.pyplot as plt
import numpy as np

# Ablation MRR results
labels = ["ICE14", "ICE05-15"]
full = [48.03, 53.68]
wo_dp = [47.50, 53.24]
wo_rtg = [46.94, 53.17]
wo_rsd = [46.86, 53.21]
wo_sys = [47.13, 53.27]

x = np.arange(len(labels))
width = 0.13               # 稍微缩短每个柱子的宽度
gap = 0.06                 # 新增：柱子之间的间隔因子

plt.figure(figsize=(11, 6))

# Colors
colors = {
    "wo_dp": "#64b4f0",
    "wo_rtg": "#f45f5d",
    "wo_rsd": "#50e873",
    "wo_sys": "#ecb856",
    "full": "#b3cdff"
}

# 新的柱子位置：中间拉开更大间隔
positions = [
    x - (2*width + 2*gap),
    x - (width + gap),
    x,
    x + (width + gap),
    x + (2*width + 2*gap)
]

bars1 = plt.bar(positions[0], wo_dp, width, color=colors["wo_dp"], label="wo. DP")
bars2 = plt.bar(positions[1], wo_rtg, width, color=colors["wo_rtg"], label="wo. RTG")
bars3 = plt.bar(positions[2], wo_rsd, width, color=colors["wo_rsd"], label="wo. RSD")
bars4 = plt.bar(positions[3], wo_sys, width, color=colors["wo_sys"], label="wo. System")
bars5 = plt.bar(positions[4], full, width, color=colors["full"], label="Full DGTR-PD")

# 🔢 显示数值
def add_values(bars):
    for bar in bars:
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width()/2,
            height + 0.03,
            f"{height:.2f}",
            ha='center', va='bottom',
            fontsize=10
        )

add_values(bars1)
add_values(bars2)
add_values(bars3)
add_values(bars4)
add_values(bars5)

plt.ylabel("MRR", fontsize=14)
plt.xticks(x, labels, fontsize=13)
plt.title("Ablation Study on ICEWS14 and ICEWS05-15 (Zoomed View)", fontsize=15)

# 放大范围
plt.ylim(46.5, 54.2)

plt.legend(fontsize=12, ncol=3)
plt.tight_layout()
plt.savefig("ablation_zoomed_with_gap.pdf")
plt.show()
