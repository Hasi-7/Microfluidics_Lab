# AER210 Microfluidics Lab — Handoff

## Current status

The image review, measurement tables, and three report figures are complete. The report itself is being assembled separately; this repository contains the supporting data and figures.

- [Measurement tables](Measurements/Image%20measurements.md): raw pixel coordinates, exposure times, calibrated lengths and speeds, and notes on ambiguous measurements.
- [Image selection sheet](Measurements/00-all-frames.jpg): all 35 TIFF frames. The marked selections have annotated copies in [`Measurements/`](Measurements/).
- [Syringe height record](Data/Syringe%20heights.jpg): settings 1–4 are 5.5, 8.5, 5.0, and 6.5 cm, respectively, measured from the tubing outlet to the syringe liquid surface with an uncertainty of ±3 mm.
- [Lab manual](Lab_Files/AER210_LabManual_2026%202.pdf) and [report guidelines](Lab_Files/AER210_LabGuidelines_2026.pdf).

## Report figures

Figure 2 in the report is the idealized setup from the lab manual. If no other figures are inserted between it and these results, use:

| Report figure | File | Result or limitation |
|---|---|---|
| 3 | [Straight-channel velocity profile](Measurements/Plots/01-straight-channel-profile.png) | 12 streaks, about 265–616 µm/s across an apparent width of 644 µm. The dashed parabola is a shape reference with a fitted peak of about 497 µm/s. |
| 4 | [Bead speed vs. syringe height](Measurements/Plots/02-velocity-vs-syringe-height.png) | Horizontal bars show ±3 mm. The asterisk at 5.5 cm marks a streak that overlaps a bright feature; that ambiguity is outside the plotted uncertainty. The four points sample different locations and do not establish a proportional trend. |
| 5 | [Sharp-bend flow: experiment and CFD](Measurements/Plots/03-sharp-bend-cfd-comparison.png) | Experimental image and CFD streamlines from the \(z=52.5\) µm slice share a physical scale. Callouts 1 and 2 mark the inner and outer corners. |

## Analysis decisions

- The \(10\times\) TIFFs use the Leica metadata scale of 0.645 µm/pixel. The 85-pixel straight-channel streak used in Methodology gives 54.8 µm and about 409 µm/s at 134.1 ms. Its example standard uncertainty is about 28 µm/s from endpoint sensitivity and exposure rounding. Calibration accuracy and shutter timing tolerance were unavailable.
- The estimated \(Re\approx0.26\) uses the largest observed projected speed and the imaged width as characteristic scales. For the circular approximation, \(D_h=D=W\); that does not establish the fabricated channel cross-section or its cross-sectional mean speed.
- The bright-field image gives an apparent wall-edge deviation of 3.7 µm, about 1.6% of the local width. The abrupt transition gives an approximate wide-to-narrow width ratio of 2.67; the gradual transition's 2.15 ratio compares two local stations, one still in the taper.
- The bend's same-frame streaks give roughly 220 and 108 µm/s, but differ in sampling position and one crosses a bright feature. The v1 and v2 frames add local streak measurements without giving a matched centreline pair.

## Reproduce the plots

From the repository root, with Python and the `matplotlib`, `numpy`, and `Pillow` packages installed:

```powershell
python plot_microfluidics.py
```

The script reads the measurement table, source TIFFs, and `Lab_Files/sharp bend 3D.dat` and regenerates the three PNGs under `Measurements/Plots/`. The annotated measurement images are separate from these plot exports.

## Remaining report work

- Insert the final plots and captions, check figure and equation references, and finish Results and Discussion and Conclusions.
- Keep the required viscous head–velocity derivation in Results and Discussion. The seven-page main report includes figures and references; the optional eighth page is reserved for the bonus derivation, not raw data.
- Carry forward the interpretation limits when comparing with theory: the projected streak speeds do not establish a matched centreline comparison across heights or through the bend.
