"""Sinh video mo phong CLT -> static/video/clt_simulation.mp4
Chay: python make_video.py   (can: numpy matplotlib imageio-ffmpeg)
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import imageio_ffmpeg
from matplotlib.animation import FFMpegWriter, FuncAnimation

matplotlib.rcParams["animation.ffmpeg_path"] = imageio_ffmpeg.get_ffmpeg_exe()

rng = np.random.default_rng(42)
SIZES = [1, 2, 5, 10, 30, 100]
N_SIM = 5000
fig, ax = plt.subplots(figsize=(8, 4.5))


def draw(i):
    ax.clear()
    n = SIZES[i]
    means = rng.exponential(1.0, (N_SIM, n)).mean(axis=1)
    ax.hist(means, bins=50, density=True, alpha=0.75, label="Histogram trung binh mau")
    x = np.linspace(0, 4, 400)
    s = 1 / np.sqrt(n)
    ax.plot(x, np.exp(-(x - 1) ** 2 / (2 * s * s)) / (s * np.sqrt(2 * np.pi)),
            "r", lw=2, label="N(1, 1/n)")
    ax.set(title=f"Phan phoi mau Exp(1): n = {n}", xlim=(0, 4), ylim=(0, 4.5),
           xlabel="Trung binh mau", ylabel="Mat do")
    ax.legend(loc="upper right")


out = Path("static/video/clt_simulation.mp4")
out.parent.mkdir(parents=True, exist_ok=True)
anim = FuncAnimation(fig, draw, frames=len(SIZES))
anim.save(out, writer=FFMpegWriter(fps=1, extra_args=["-pix_fmt", "yuv420p"]))
print("Da tao", out)
