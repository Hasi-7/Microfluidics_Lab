# AER210 microfluidics — image measurements

All 35 source TIFFs were screened by comparing thumbnails, then the most useful regions were inspected at native resolution and enlarged for endpoint selection. Annotated PNGs are full-size copies (1392 × 1040). Coordinates use the top-left origin (x right, y down). Streak brackets are offset slightly to leave streaks visible; the tables record the actual endpoint picks. Cyan brackets mark measured streaks, green marks channel widths, and uncertainty notes are listed in the tables.

## Straight-channel profile

[Annotated straight profile](01-straight-profile.png), from `straight_velocity10001.tif`. It shows streaks at more heights across the frame than the brighter or more crowded straight-channel candidates. The local x component is estimated from horizontal endpoint separation, taking the x axis along the channel. The wall bands near the image borders give an approximate upper reference at y = 20 px and a width of 999 px. The distances and normalized coordinates therefore use that apparent width; their uncertainty includes the wall locations. These readings are individual projected speeds, with visible scatter and uneven transverse coverage. No zero-velocity wall points were added.

| ID | End 1 (px) | End 2 (px) | Length (px) | Length (µm) | Exposure (ms) | Speed (µm/s) | From upper wall (px) | From upper wall (µm) | y/W | Reading notes |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| P01 | (600, 64) | (691, 64) | 91 | 58.7 | 134.1 | 438 | 44 | 28.4 | 0.044 | Near upper wall |
| P02 | (563, 224) | (691, 224) | 128 | 82.6 | 134.1 | 616 | 204 | 131.6 | 0.204 | Faint left endpoint |
| P03 | (1122, 322) | (1236, 322) | 114 | 73.5 | 134.1 | 548 | 302 | 194.8 | 0.302 | Faint endpoints |
| P04 | (604, 354) | (707, 354) | 103 | 66.4 | 134.1 | 495 | 334 | 215.4 | 0.334 | Faint left endpoint |
| P05 | (506, 408) | (591, 408) | 85 | 54.8 | 134.1 | 409 | 388 | 250.3 | 0.388 | Usable |
| P06 | (421, 492) | (478, 492) | 57 | 36.8 | 134.1 | 274 | 472 | 304.4 | 0.472 | Faint; near small spots |
| P07 | (359, 594) | (437, 594) | 78 | 50.3 | 134.1 | 375 | 574 | 370.2 | 0.575 | Faint; parallel track nearby |
| P08 | (460, 677) | (518, 677) | 58 | 37.4 | 134.1 | 279 | 657 | 423.8 | 0.658 | Separate thin track below bright streak |
| P09 | (849, 746) | (921, 746) | 72 | 46.4 | 134.1 | 346 | 726 | 468.3 | 0.727 | Usable |
| P10 | (534, 823) | (619, 823) | 85 | 54.8 | 134.1 | 409 | 803 | 517.9 | 0.804 | Usable |
| P11 | (473, 910) | (556, 910) | 83 | 53.5 | 134.1 | 399 | 890 | 574.1 | 0.891 | Faint endpoints |
| P12 | (795, 966) | (850, 966) | 55 | 35.5 | 134.1 | 265 | 946 | 610.2 | 0.947 | Near lower wall; faint right endpoint |

## Syringe-height series

The [syringe-height note](../Data/Syringe%20heights.jpg) records four numbered heights. The table matches the note's numbering to `straight_new_velocity1.tif` through `straight_new_velocity4.tif`, the only four-file velocity series. The heights were measured from the tubing outlet to the syringe liquid surface, so they represent the elevation difference \(H\). The height uncertainty was ±0.3 cm.

Picks are in the central band but at different positions within it, and focal depths were not verified. File 1 has no clean matched pick in that band: H1a merges with bright material. H3b is a lower-confidence second pick, closer in x to H4a. Treat the speeds as screening measurements rather than a controlled centerline comparison.

| ID | Annotated file | Elevation difference H (cm) | End 1 (px) | End 2 (px) | Length (px) | Length (µm) | Exposure (ms) | Speed (µm/s) | Reading notes |
|---|---|---:|---|---|---:|---:|---:|---:|---|
| H1a | [File 1](02-run-1.png) | 5.5 | (354, 466) | (468, 466) | 114 | 73.5 | 140.8 | 522 | Provisional; right end meets bright feature |
| H2a | [File 2](02-run-2.png) | 8.5 | (242, 559) | (304, 561) | 62 | 40.0 | 140.8 | 284 | Usable; x is left of the File 1 pick |
| H3a | [File 3](02-run-3.png) | 5 | (658, 550) | (707, 550) | 49 | 31.6 | 140.8 | 224 | Usable; farther right than the other files' picks |
| H3b | [File 3](02-run-3.png) | 5 | (366, 518) | (412, 518) | 46 | 29.7 | 140.8 | 211 | Provisional; track intersects a bright spot |
| H4a | [File 4](02-run-4.png) | 6.5 | (342, 456) | (382, 456) | 40 | 25.8 | 140.8 | 183 | Usable; faint and offset from the midline |

## Geometry and wall imperfections

| ID | Source | End 1 (px) | End 2 (px) | Distance (px) | Distance (µm) | Reading notes |
|---|---|---|---|---:|---:|---|
| W1 | `straight_velocity10001.tif` | (910, 20) | (910, 1019) | 999.0 | 644.4 | Approximate centres of wall bands; upper edge close to image boundary |
| W2 | `BF_roughness_straight.tif` | (700, 331) | (700, 697) | 366.0 | 236.1 | Inner edges of the dark wall bands; x=700 |
| R1 | `BF_roughness_straight.tif` | (626, 694.7) | (626, 689) | 5.7 | 3.7 | Apparent inward excursion relative to local lower-wall baseline; feature origin uncertain |
| A1 | `sharp_converge_final.tif` | (399, 329) | (399, 705) | 376.0 | 242.5 | Picked at centres of thick fluorescence bands; approximate |
| A2 | `sharp_converge_final.tif` | (671, 20) | (671, 1025) | 1005.0 | 648.2 | Picked at centres of thick fluorescence bands; bottom band touches border; approximate |
| G1 | `soft_converge_v4.tif` | (298, 289) | (298, 660) | 371.0 | 239.3 | Local projected width near flat narrow section |
| G2 | `soft_converge_v4.tif` | (1276, 101) | (1276, 900) | 799.0 | 515.4 | Local projected width; taper still in frame |
| B1 | `sharp_bendv20001.tif` | (350, 383) | (350, 736) | 353.0 | 227.7 | Width between wall bands on the horizontal leg |
| B2 | `sharp_bendv20001.tif` | (479, 149) | (847, 149) | 368.0 | 237.4 | Width between wall bands on the vertical leg |

- [Wall imperfections](03-wall-imperfections.png): the inward lower-wall excursion is about **3.7 µm**, or **1.6%** of the local width (W2). The inner edge was picked with a grayscale cutoff of 75/255 and a seven-pixel median along x. The peak is relative to the line joining the edge at x = 580 and 640 px. Cutoffs of 65, 75 and 85 give peak deviations of 6.5, 5.7, and 6.4 px. This tests edge-picking sensitivity; it does not establish whether the feature is wall material or adhered debris. The large loop at left crosses the wall line and was excluded as an unconfirmed feature. The bright-field frame shows a much narrower apparent section than the profile frame; use W1 for the profile.
- [Abrupt transition](04-abrupt-transition.png): wide:narrow apparent width ratio **2.67**. Under constant depth and equal centerline-to-mean speed factors, the predicted narrow-to-wide centerline speed ratio is the same. Both wall bands are thick and the lower wide band touches the frame, so treat the ratio as approximate. [Abrupt expansion reference](06-abrupt-expansion-reference.png) has streaks spreading on the wide side but does not show a complete wide cross-section.
- [Gradual transition](05-gradual-transition.png): the two marked local widths give a ratio of **2.15**. The wider station still lies in the taper, so this is a local area/width comparison at those stations rather than a fully developed endpoint ratio. The streaks align more gradually with the channel than in the abrupt image; neither frame by itself establishes recirculation or flow direction.

## Bends

[The annotated sharp-bend image](07-sharp-bend-measurements.png) shows both legs. Their apparent widths are about **228 and 237 µm**. B3 spans the full visible horizontal trace, including the bright region it crosses. Its apparent speed assumes the trace on either side of the bright region came from the same bead. B4 is the vertical-leg streak in that same frame. B3 is farther from the channel midline than B4, so the two values are local projected speeds with different sampling positions.

| ID | Source | End 1 (px) | End 2 (px) | Length (px) | Length (µm) | Exposure (ms) | Length/exposure (µm/s) | Reading notes |
|---|---|---|---|---:|---:|---:|---:|---|
| B3 | [Sharp bend 20001](07-sharp-bend-measurements.png) | (70, 611) | (170, 610) | 100.0 | 64.5 | 292.8 | 220 | Horizontal leg; full visible span crosses a bright region |
| B4 | [Sharp bend 20001](07-sharp-bend-measurements.png) | (652, 77) | (651, 126) | 49.0 | 31.6 | 292.8 | 108 | Vertical leg; close to its midline |
| B5 | [Sharp bend v1](10-sharp-bend-v1-streak.png) | (675, 699) | (745, 671) | 75.7 | 48.8 | 265.6 | 184 | Curved trace near the outer wall; first endpoint is close to bright material |
| B6 | [Sharp bend v2](11-sharp-bend-v2-streak.png) | (412, 664) | (500, 658) | 88.2 | 56.9 | 240.9 | 236 | Nearly straight trace on the horizontal side of the turn; crosses a bright spot near its right end |

B5 was measured along a polyline through `(675, 699)`, `(690, 694)`, `(710, 688)`, `(730, 680)`, and `(745, 671)`. The long curved trace in v1 overlaps bright features, so the shorter outer trace was selected. No clear matched vertical-leg streak was resolved in either v1 or v2. B5 and B6 are useful local measurements, but do not form a before/after pair.

[Sharp bend for CFD comparison](08-sharp-bend-CFD-reference.png) shows curved traces through the turning region and marks corresponding inner and outer corners. [Rounded bend](09-rounded-bend-reference.png) is a qualitative reference; a matched centerline pair was not resolved.

## Processing notes

Each selected image's exposure and pixel scale were read from its corresponding `Data/.Metadata/*.tif.cal.xml`. Length is the marked pixel span times 0.645 µm/px, and speed divides length by exposure in seconds. Geometry readings are apparent in-plane dimensions. Endpoint coordinates are working picks, not subpixel estimates. Displayed decimal places are for traceability, not accuracy. Use re-picks or threshold sensitivity on representative isolated streaks to estimate endpoint uncertainty, and carry the shared calibration uncertainty separately if available.

[Image-selection contact sheet](00-all-frames.jpg)
