"""Reproduce the figure from the paired t-test summaries in the 2024 presentation."""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

# Each row is paired within 30 students. The last contrast is regular minus quick.
# Time units follow the original R output. Pages 22, 23, 26, 28, 30.
rows = [
    ("좌석 잔여 시간 확인", 1.442333, 4.9451),
    ("좌석 예약", 5.710333, 7.8086),
    ("스터디룸 일반 예약", 7.070000, 13.696),
    ("스터디룸 빠른 예약", 7.041000, 9.0963),
    ("일반 예약 - 빠른 예약", -0.9676667, -1.3451),
]
critical = 2.045229642  # t(29), 97.5th percentile
root = Path(__file__).resolve().parent

def plot():
    available = {f.name for f in font_manager.fontManager.ttflist}
    font = next((f for f in ["Apple SD Gothic Neo", "Noto Sans CJK KR", "Noto Sans KR",
                             "Malgun Gothic", "NanumGothic", "Nanum Gothic"] if f in available), None)
    if not font:
        raise RuntimeError("Install a Korean font such as Noto Sans KR.")
    (root / "figures").mkdir(exist_ok=True)
    plt.rcParams.update({"font.family": font, "axes.unicode_minus": False})
    ink, muted, teal, rust = "#182e43", "#485f74", "#00766d", "#a3481f"
    fig = plt.figure(figsize=(11.6, 6.4), facecolor="white")
    fig.text(.035, .93, "예약에 걸린 시간은 어떻게 달라졌을까?", fontsize=21,
             weight="bold", color=ink)
    fig.text(.035, .869, "재학생 30명  ·  점은 평균 시간 차이, 선은 양측 95% 신뢰구간", fontsize=12.8, color=muted)
    ax = fig.add_axes([.305, .161, .503, .621])
    ax.set_xlim(-3, 10)
    ax.set_ylim(-.65, 6.48)
    ax.set_axisbelow(True)
    ax.set_yticks([])
    ax.set_xticks(np.arange(-2, 11, 2))
    ax.tick_params(length=0, labelsize=11, colors=muted, pad=9)
    ax.spines[:].set_visible(False)
    ax.grid(axis="x", color="#e9eef1", linewidth=1)
    ax.axvline(0, color="#607987", lw=1.35)
    def txt(x, y, s, sz=13, color=ink, weight="regular"):
        fig.text(x, .161+.621*(y+.65)/7.13, s, fontsize=sz, color=color, va="center", weight=weight)
    txt(.035,6.12,"기존 화면 - 개선 화면",13,teal,"bold")
    txt(.83,6.12,"평균 차이   [95% CI]",11,muted)
    txt(.035,1.1,"개선 화면 내 두 경로 비교",13,rust,"bold")
    for i, ((name, mean, t), y) in enumerate(zip(rows, [5.1,4.16,3.22,2.28,0.08])):
        margin = critical * abs(mean/t)
        color = teal if i < 4 else rust
        txt(.035,y,name)
        ax.errorbar(mean,y,xerr=margin,fmt="o",ms=10,elinewidth=3,capsize=5,capthick=1.8,
                    color=color,markeredgecolor="white",markeredgewidth=1.25)
        txt(.83,y,f"{mean:.2f}",12.5,color,"bold")
        txt(.89,y,f"[{mean-margin:.2f}, {mean+margin:.2f}]",10.7,muted)
    fig.text(.035,.028,"제출 발표자료 22·23·26·28·30쪽의 평균차와 t값으로 재구성  ·  발표자료에 시간 단위 미기재",fontsize=10.3,color=muted)
    fig.savefig(root/"figures"/"time-comparison.png",dpi=150,facecolor="white")
    plt.close(fig)

if __name__ == "__main__":
    plot()
