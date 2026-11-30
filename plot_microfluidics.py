"""Generate the three AER210 report figures from the measurement table and raw data.

Run with: python plot_microfluidics.py
Dependencies: matplotlib, numpy, Pillow
"""

import re
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from PIL import Image


ROOT = Path(__file__).resolve().parent
MEASUREMENTS = ROOT / "Measurements"
OUTPUT = MEASUREMENTS / "Plots"
SCALE = 0.645  # µm/pixel
HEIGHT_UNCERTAINTY_CM = 0.3  # Reported ±3 mm
MU = "\N{MICRO SIGN}"
BLUE = "#155681"
ORANGE = "#a24c18"


def coordinates(cell):
    return tuple(int(value) for value in re.findall(r"\d+", cell))


def read_streaks():
    table = (MEASUREMENTS / "Image measurements.md").read_text(encoding="utf-8")
    profile, heights = [], []
    for line in table.splitlines():
        columns = [cell.strip() for cell in line.strip("|").split("|")]
        if re.fullmatch(r"P\d+", columns[0]):
            _, start, end, _, _, exposure, _, offset, *_ = columns
            profile.append((float(offset), coordinates(start), coordinates(end), float(exposure)))
        elif re.fullmatch(r"H[1-4]a", columns[0]):
            label, _, height, start, end, _, _, exposure, _, note = columns
            heights.append((int(label[1]), float(height), coordinates(start), coordinates(end),
                            float(exposure), note.startswith("Provisional")))
    if len(profile) < 9 or sorted(row[0] for row in heights) != [1, 2, 3, 4]:
        raise ValueError("Expected the straight profile and four primary syringe-height picks.")
    return profile, heights


def red_channel(name):
    with Image.open(ROOT / "Data" / f"{name}.tif") as image:
        return np.asarray(image.convert("RGB").getchannel("R"), dtype=float)


def speed_with_reading_uncertainty(red, start, end, exposure_ms, *, streamwise=False):
    """Use local threshold/row sensitivity and metadata rounding, as in Error Analysis."""
    x1, y1 = start
    x2, y2 = end
    length = x2 - x1 if streamwise else np.hypot(x2 - x1, y2 - y1)
    x = np.arange(max(0, x1 - 25), min(red.shape[1], x2 + 26))
    centerline = np.rint(np.interp(x, [x1, x2], [y1, y2])).astype(int)
    midpoint = (x1 + x2) // 2 - x[0]
    spans = []
    for shift in (-1, 0, 1):
        y = centerline + shift
        signal = red[y[None, :] + np.arange(-1, 2)[:, None], x].max(axis=0)
        offsets = np.arange(-7, 8) if streamwise else np.array([-8, -7, -6, -5, 5, 6, 7, 8])
        background = np.median(red[y[None, :] + offsets[:, None], x], axis=0)
        for threshold in (15, 20, 25, 30, 35):
            indices = np.flatnonzero(signal - background >= threshold)
            for segment in np.split(indices, np.flatnonzero(np.diff(indices) > 1) + 1):
                if segment.size and segment[0] <= midpoint <= segment[-1]:
                    lower, upper = segment[[0, -1]]
                    if lower != 0 and upper != x.size - 1:
                        spans.append((upper - lower) * length / (x2 - x1))
                    break
    if not spans:
        raise ValueError(f"No usable threshold measurements for {start} to {end}")
    length_uncertainty = max(1, max(abs(span - length) for span in spans)) / np.sqrt(3)
    time = exposure_ms / 1000
    time_uncertainty = 0.0001 / np.sqrt(12)
    speed = SCALE * length / time
    uncertainty = np.hypot(SCALE * length_uncertainty / time, speed * time_uncertainty / time)
    return speed, uncertainty


def report_axes(title, xlabel, ylabel):
    fig, ax = plt.subplots(figsize=(6.4, 3.75), layout="constrained")
    ax.set(xlabel=xlabel, ylabel=ylabel)
    ax.set_title(title, fontsize=12, pad=10)
    ax.spines[["right", "top"]].set_visible(False)
    ax.grid(axis="y", color="#dde5ed", linewidth=0.7)
    ax.set_axisbelow(True)
    return fig, ax


def save(fig, name):
    fig.savefig(OUTPUT / f"{name}.png", dpi=320, facecolor="white",
                bbox_inches="tight", pad_inches=0.16)
    plt.close(fig)


def plot_profile(profile):
    red = red_channel("straight_velocity10001")
    position = np.array([row[0] for row in profile]) * SCALE
    speed, uncertainty = np.array([
        speed_with_reading_uncertainty(red, start, end, time, streamwise=True)
        for _, start, end, time in profile
    ]).T
    width = 999 * SCALE
    # Circular, fully developed Poiseuille reference on a diameter; fit amplitude only.
    shape = 4 * (position / width) * (1 - position / width)
    peak = np.dot(shape, speed) / np.dot(shape, shape)
    x = np.linspace(0, width, 200)
    fig, ax = report_axes("Straight-Channel Velocity Profile",
                          f"Distance from upper wall ({MU}m)", f"Streamwise speed ({MU}m/s)")
    ax.errorbar(position, speed, yerr=uncertainty, fmt="o", color=BLUE, capsize=2.5,
                markersize=4.5, label="Measured streaks")
    ax.plot(x, peak * 4 * (x / width) * (1 - x / width), "--", color=ORANGE,
            label="Parabolic reference (peak fitted)")
    ax.set(xlim=(-12, width + 12), ylim=(0, None))
    ax.legend(loc="lower center", frameon=False)
    save(fig, "01-straight-channel-profile")
    print(f"Straight profile: {len(profile)} points, fitted reference peak {peak:.1f} {MU}m/s")


def plot_heights(heights):
    fig, ax = report_axes("Bead Speed vs. Syringe Height",
                          "Syringe liquid surface above outlet, H (cm)",
                          f"Local projected bead speed ({MU}m/s)")
    for number, height, start, end, time, provisional in heights:
        red = red_channel(f"straight_new_velocity{number}")
        speed, uncertainty = speed_with_reading_uncertainty(red, start, end, time)
        color = ORANGE if provisional else BLUE
        ax.errorbar(height, speed, xerr=HEIGHT_UNCERTAINTY_CM, yerr=uncertainty,
                    fmt="o", color=color, capsize=3,
                    markersize=3, markerfacecolor="white" if provisional else color,
                    barsabove=True,
                    label="* Image artifact not included in the error bar" if provisional else None)
        label_offset = (-7, 7) if number == 2 else (7, 6)
        ax.annotate(f"Height {number}" + ("*" if provisional else ""),
                    (height, speed), xytext=label_offset, textcoords="offset points",
                    ha="right" if number == 2 else "left", color=color, fontsize=9)
        print(f"Setting {number}: {height:g} cm, {speed:.1f} +/- {uncertainty:.1f} {MU}m/s")
    ax.set(xlim=(4.65, 8.85), ylim=(0, None), xticks=sorted(row[1] for row in heights))
    ax.legend(loc="lower right", frameon=False, fontsize=9)
    save(fig, "02-velocity-vs-syringe-height")


def plot_bend():
    data = np.loadtxt(ROOT / "Lab_Files" / "sharp bend 3D.dat", delimiter=",", skiprows=1)
    depth = np.unique(data[:, 2])
    z = depth[len(depth) // 2]
    section = data[data[:, 2] == z]
    # Register both outer corners at the origin. The shared inverted display
    # axis reflects the CFD geometry vertically to match the image orientation.
    x = np.unique(section[:, 0]) - 100
    y = np.unique(section[:, 1]) - 100
    shape = (y.size, x.size)
    order = np.lexsort((section[:, 0], section[:, 1]))
    u = np.ma.masked_invalid(section[order, 3].reshape(shape))
    v = np.ma.masked_invalid(section[order, 4].reshape(shape))
    valid = ~np.ma.getmaskarray(u)
    if not (valid[0, -1] and valid[-1, 0] and not valid[0, 0]):
        raise ValueError("CFD slice does not match the experimental bend orientation.")

    fig, (experiment, model) = plt.subplots(1, 2, figsize=(7.4, 4.4), layout="constrained")
    fig.suptitle("Sharp-Bend Flow: Experiment and CFD", fontsize=12)
    with Image.open(ROOT / "Data" / "sharp_bendv1.tif") as image:
        pixels = np.asarray(image.convert("RGB"))
    height, width = pixels.shape[:2]
    outer_x, outer_y = 839, 744
    experiment.imshow(pixels, extent=(-outer_x * SCALE, (width - outer_x) * SCALE,
                                      (height - outer_y) * SCALE, -outer_y * SCALE))
    model.contourf(x, y, valid.astype(float), levels=[0.5, 1.5], colors=["#e7f0f7"])
    model.contour(x, y, valid.astype(float), levels=[0.5], colors=["#627487"], linewidths=0.9)
    model.streamplot(x, y, u, v, density=1.25, linewidth=0.8, arrowsize=0.8, color=BLUE)
    experiment.set_title("A. Experimental bead paths", loc="left")
    model.set_title(f"B. CFD streamlines at z = {z:.1f} {MU}m", loc="left")
    for ax in (experiment, model):
        ax.set(xlim=(-310, 22), ylim=(22, -310), aspect="equal",
               xlabel=f"x ({MU}m)", xticks=[-300, -200, -100, 0],
               yticks=[-300, -200, -100, 0])
    experiment.set_ylabel(f"Image-plane y ({MU}m)")
    model.tick_params(labelleft=False)
    for ax, points, color, box in (
        (experiment, [((-249, -238), (-288, -265)), ((-15, -12), (-53, -51))], "white", "#2a1c19"),
        (model, [((-100, -100), (-154, -142)), ((-8, -8), (-53, -51))], "#182d40", "white"),
    ):
        for label, (target, text) in zip(("1", "2"), points):
            ax.annotate(label, xy=target, xytext=text, color=color, ha="center", va="center",
                        fontweight="bold", bbox=dict(boxstyle="circle,pad=0.25", fc=box, ec=color),
                        arrowprops=dict(arrowstyle="->", color=color, lw=1.1))
    save(fig, "03-sharp-bend-cfd-comparison")
    print(f"CFD: {x.size} x {y.size} slice; z = {z:.3f} {MU}m")


if __name__ == "__main__":
    OUTPUT.mkdir(exist_ok=True)
    plt.rcParams.update({"font.size": 10, "axes.titlesize": 10, "axes.labelsize": 10})
    profile_rows, height_rows = read_streaks()
    plot_profile(profile_rows)
    plot_heights(height_rows)
    plot_bend()
