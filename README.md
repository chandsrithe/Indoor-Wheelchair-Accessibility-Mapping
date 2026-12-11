# Indoor Wheelchair Accessibility Mapping and Route Planning

**3D Accessibility-Aware Indoor Environment Reconstruction and Risk-Aware Navigation Using RGB-D Images**

> **Important Disclaimer:** This project is an **offline research prototype** developed on historical RGB-D benchmark data. It has **not** been validated as an autonomous wheelchair navigation system with real wheelchair users, clinical trials, or physical robotic hardware.

---

## 1. Problem Statement

Conventional indoor 2D navigation pipelines typically construct occupancy grids from a thin horizontal range slice (e.g., `0.20–0.40 m` above the floor). For a seated wheelchair user, a 2D slice misses critical spatial hazards:
- **Overhanging or protruding obstacles** above the slice (such as tabletops, desks, shelves, and wall fixtures up to `1.40 m`).
- **Low-level floor hazards** below the slice (such as cables, thresholds, and low clutter in `0.06–0.15 m`).
- **Narrow passages and poorly observed floor regions** where sensor coverage is sparse or depth measurements are noisy.

This project reconstructs a 3D indoor environment from RGB-D frames, derives height-aware occupancy and hazard layers, estimates local passage widths and observation uncertainty, and evaluates an accessibility- and uncertainty-aware A* planner against baseline 2D and fixed-clearance planners.

---

## 2. Project Objectives

1. Associate and preprocess synchronized RGB and depth frames alongside ground-truth camera poses from the **TUM RGB-D** benchmark (`rgbd_dataset_freiburg1_room`).
2. Compare direct multi-frame point-cloud merging (`10`, `20`, `50` frames) with volumetric **TSDF** reconstruction (`150` frames), diagnose and resolve the zero-point `ScalableTSDFVolume` failure in Open3D `0.20.0`, and generate top-view and side-view comparisons.
3. Evaluate standalone frame-to-frame **RGB-D visual odometry** against ground-truth mocap poses using Rigid SE(3) alignment and Absolute Trajectory Error (**ATE RMSE**).
4. Localize semantic indoor objects in 3D world coordinates using **YOLOv8n** and depth back-projection.
5. Build a **3D height-aware accessibility grid** (`0.05 m` resolution) distinguishing known free floor, 2D slice obstacles, 3D body-envelope obstacles, overhead/protruding hazards, low floor hazards, observation uncertainty, and estimated passage widths.
6. Benchmark **Baseline (2D slice)**, **Clearance (0.30 m)**, and **Proposed (3D + accessibility + uncertainty)** A* planners on identical valid start–goal pairs.

---

## 3. Dataset Details and Source

- **Dataset:** TUM RGB-D Benchmark — `rgbd_dataset_freiburg1_room`
- **Source:** Technical University of Munich (TUM) Computer Vision Group — [TUM RGB-D Dataset](https://cvg.cit.tum.de/data/datasets/rgbd-dataset/download)
- **Raw Sequence Contents:**
  - `1,362` RGB images (`640 × 480`, `uint8`) listed in `rgb.txt`
  - `1,360` Depth images (`640 × 480`, `uint16`, `depth_scale = 5000.0` raw units per metre) listed in `depth.txt`
  - `4,887` motion-capture ground-truth poses (`t, tx, ty, tz, qx, qy, qz, qw`) spanning `48.9 s` (`17.5 m` camera path) in `groundtruth.txt`
- **Experimental Sampling:** `N_FRAMES = 150` evenly spaced RGB frames (`step = 9`) matched to nearest depth images within `20 ms` (`mean timestamp gap = 9.32 ms`) and nearest ground-truth pose within `50 ms`.

---

## 4. Software Requirements and Dependencies

- **Python:** 3.11+ (tested on Python 3.14.5 on Windows)
- **Core Libraries (`requirements.txt`):**
  - `open3d>=0.20.0` (tested with `0.20.0`)
  - `ultralytics>=8.0.0` (tested with `8.4.120`, `yolov8n.pt`)
  - `plotly>=5.0.0`
  - `scikit-image>=0.22.0` (`medial_axis` skeletonization)
  - `scikit-learn>=1.4.0` (`roc_auc_score`, classification consistency metrics)
  - `opencv-python`, `scipy`, `pandas`, `numpy`, `matplotlib`, `nbformat`, `nbclient`, `ipykernel`

---

## 5. Installation Instructions

```powershell
# 1. Clone the repository
git clone https://github.com/chandsrithe/Indoor-Wheelchair-Accessibility-Mapping.git
cd Indoor-Wheelchair-Accessibility-Mapping

# 2. Create and activate a virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# 3. Install Python dependencies
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

## 6. Dataset Extraction and Configuration Instructions

Download `rgbd_dataset_freiburg1_room.tgz` from the TUM RGB-D website and extract it into `data/`:

```powershell
mkdir data -Force
tar -xzf C:\path\to\rgbd_dataset_freiburg1_room.tgz -C .\data
```

Verify the resulting directory layout:

```text
data/rgbd_dataset_freiburg1_room/
├── rgb/
├── depth/
├── rgb.txt
├── depth.txt
├── groundtruth.txt
└── accelerometer.txt
```

The notebook (`CV_Endsem_final.ipynb`) automatically detects `data/rgbd_dataset_freiburg1_room` when executed from the repository root (with an optional Google Colab picker fallback if `google.colab` is active and the local folder is absent).

---

## 7. Complete Project Workflow & Major Modules

1. **RGB-D Association & Pose Alignment (`Cells 4–14`):** Loads intrinsics (`fx=517.3, fy=516.5, cx=318.6, cy=255.3`, `640×480`, `depth_scale=5000.0`), associates `150` RGB–depth pairs (`mean gap 9.32 ms`), inspects missing depth pixels (`~19.0%` on the middle frame), and attaches ground-truth camera-to-world poses `T` (4×4 homogeneous transform from quaternion + translation).
2. **Single-Frame & Multi-Frame Reconstruction (`Cells 15–18`):**
   - Back-projects single frames to 3D (`frame_cloud`) and merges `10`, `20`, and `50` evenly spaced frames (`0.02 m` voxel downsampling + statistical outlier removal).
   - Diagnoses and fixes TSDF volumetric integration (replacing broken Open3D `0.20.0` `ScalableTSDFVolume` with Tensor `o3d.t.geometry.VoxelBlockGrid`), producing `282,899` filtered surface points (`2,458` active blocks, `4,056,432` valid-weight voxels) used by all downstream accessibility modules.
3. **RGB-D Visual Odometry Validation (`Cells 19–20`):** Runs hybrid photometric + geometric `compute_rgbd_odometry` across the `149` consecutive sampled frame pairs (rejecting jumps `>= 0.4 m` or `>= 25°`), aligns estimated trajectory to ground truth via Kabsch/Umeyama SE(3) rigid alignment, and computes **ATE RMSE**. *(Note: reconstruction and mapping use ground-truth mocap poses; odometry is benchmarked separately.)*
4. **3D Semantic Object Localization (`Cells 21–22`):** Runs `YOLOv8n` (`conf >= 0.35`) on `15` sampled frames, takes median valid depth over the central 50% of each bounding box, projects to world coordinates, and de-duplicates same-class detections within `0.6 m`.
5. **Height-Aware Occupancy & Uncertainty Mapping (`Cells 23–24`):**
   - Estimates `floor_h = 0.05 m` from the histogram mode of the lowest 30% of points.
   - Projects points onto a `0.05 m` 2D grid (`MIN_PTS=3`, `LOW_MIN_PTS=4`) across three bands: `SLICE = (0.20, 0.40) m`, `BODY = (0.15, 1.40) m`, and `LOW = (0.06, 0.15) m`, filtering hazard blobs smaller than `HAZ_MIN_CELLS = 8`.
   - Computes per-cell observation uncertainty `U` (`70%` inverse frame observation count relative to `OBS_REF=5`, `30%` floor-height standard deviation relative to `0.05 m`, smoothed with a `3×3` filter; unobserved cells set to `1.0`).
   - Computes Euclidean distance transform clearance (`clear`) and estimated traversable width (`width_map = max(2 * clear - 0.05, 0)`).
6. **Hazard Cataloging & Passage Bottleneck Estimation (`Cells 25–26`):** Exports detected overhead/protruding and low hazards (`hazards.csv`) linked to nearest YOLO objects within `0.8 m`, and extracts medial-axis skeleton bottlenecks in `[0.50 m, 1.50 m)` (`passages.csv`), classifying passages using uncertainty-first gating (`U > 0.6`, `WC_ACCESS = 0.90 m`, `WC_MIN = 0.80 m`).
7. **Risk-Aware A* Path Planning & Consistency Evaluation (`Cells 27–32`):**
   - Compares three 8-connected A* planners (no diagonal corner-cutting) across `6` identical start–goal pairs in the largest 4-connected `common_free` component (`>= 1.5 m` apart):
     - **Baseline (`slice map`):** blocked on `occ_slice | ~known_free`, unit step cost.
     - **Clearance `0.30 m`:** `occ_slice` dilated by a `0.30 m` disk `| ~known_free`, unit step cost.
     - **Proposed (`3D + access + uncertainty`):** blocked on `occ_body | hazard_low | (width_map < 0.80 m) | ~known_free`, traversal cost `1 + 3.0*H + 3.0*U + 2.0*A` (`HAZ_R = 0.40 m`, `WC_COMFORT = 1.20 m`).
   - Exports an interactive Plotly 3D map (`navigation_3d.html`) and internal map-consistency metrics (`uncertainty_metrics.csv`, `classification_metrics.csv`).

---

## 8. Reconstruction Results (including TSDF Root Cause & Fix)

### TSDF Root Cause
In **Open3D `0.20.0`**, `o3d.pipelines.integration.ScalableTSDFVolume` contains a known regression (Open3D Issue #7592) where `integrate()` allocates **0 active voxels** (`extract_voxel_point_cloud() == 0`, `extract_point_cloud() == 0`) on valid metric depth inputs even when depth scaling (`5000.0`), intrinsics, and `np.linalg.inv(T)` world-to-camera extrinsics are valid.

Replacing `ScalableTSDFVolume` with Open3D's Tensor sparse hashed **`o3d.t.geometry.VoxelBlockGrid`** (`voxel_size=0.02 m`, `sdf_trunc=0.06 m` via `trunc_voxel_multiplier=3.0`, `depth_max=3.5 m`, `weight_threshold=1.0`) resolves the failure:
- **Valid depth pixels across 150 frames:** `34,586,383` (mean `230,576` / frame, `75.1%`, range `[0.468 m, 3.493 m]`)
- **Active 16³ voxel blocks:** `2,458` | **Valid-weight voxels:** `4,056,432` | **TSDF range:** `[-1.0000, 1.0000]`

| Method | Frames | Points | Time (s) | Notes |
|---|---:|---:|---:|---|
| Direct merge | 10 | 113,838 | 1.67 | 2 cm voxel downsample + outlier removal |
| Direct merge | 20 | 204,124 | 3.30 | 2 cm voxel downsample + outlier removal |
| Direct merge | 50 | 366,870 | 7.97 | 2 cm voxel downsample + outlier removal |
| `ScalableTSDFVolume` (before fix) | 150 | 0 | 9.46 | Open3D `0.20.0` regression (`0` active voxels) |
| **`VoxelBlockGrid` TSDF (fixed)** | **150** | **282,899** | **10.28** | `288,914` raw surface points; used downstream |

---

## 9. Visual Odometry Results (`outputs/fr1_room/Results/odometry_ate.csv`)

- **Successful consecutive pairs:** `136 / 149` (sampled at `step = 9`, ~`0.3 s` / frame gap)
- **ATE RMSE (after SE(3) rigid alignment):** `0.964 m`
- **Maximum position error:** `1.724 m`
- *(Because sparse `step = 9` sampling creates larger inter-frame baselines than full 30 Hz tracking, standalone odometry accumulates drift; ground-truth poses are used for map reconstruction.)*

---

## 10. Accessibility Mapping Results (on Fixed TSDF Reconstruction)

- **Estimated floor height:** `0.050 m`
- **Detected 3D hazards (`hazards.csv`):** `23` total (`21` overhead/protruding obstacles in `0.15–1.40 m` missed by the 2D slice + `2` low hazards in `0.06–0.15 m`)
- **Detected YOLOv8n objects (`objects.csv`):** `15` unique object sightings across `15` frames
- **Detected narrow passage bottlenecks (`passages.csv`):** `0` skeleton local minima in `[0.50 m, 1.50 m)` on the denser TSDF floor grid *(compared to `1` accessible `1.44 m` passage on the sparser 50-frame merge)*
- **Internal Map-Consistency Evaluation (`classification_metrics.csv`, `uncertainty_metrics.csv`):**
  - **Baseline 2D Slice vs. 3D Obstacle Reference:** Recall = `0.162` (misses `83.8%` of 3D/low obstacles), Precision = `1.000`, F1 = `0.279`, Risk-Cost ROC-AUC = `0.581`
  - **Proposed 3D-Aware Continuous Risk Cost:** Risk-Cost ROC-AUC = **`0.888`**
  - **Uncertainty Height-Anomaly ROC-AUC:** **`0.683`** (`4,761` valid cells, threshold `0.03 m`)

---

## 11. Path-Planning Comparison (`outputs/fr1_room/Results/planner_summary.csv`)

Evaluated across `6` identical valid start–goal pairs (`244` common free-space cells, `>= 1.5 m` separation):

| Planner | Success | Avg Time (s) | Expanded Nodes | Path Length (m) | Hazard Hits | Access Violations (`width < 0.80 m`) | Min Clearance (m) | Mean Uncertainty `U` |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline (slice map) | 6 / 6 | 0.004 | 94.0 | 1.600 | 0.0 | 1.000 | 0.451 | 0.353 |
| Clearance `0.30 m` | 6 / 6 | 0.004 | 94.0 | 1.600 | 0.0 | 1.000 | 0.451 | 0.353 |
| **Proposed (3D+access+uncertainty)** | **6 / 6** | **0.008** | **203.5** | **1.621** | **0.0** | **0.000** | **0.472** | **0.387** |

The proposed planner eliminates all narrow-width accessibility violations (`1.0 → 0.0`) and increases minimum obstacle clearance (`0.451 m → 0.472 m`) with only a `+1.3%` (`+0.021 m`) increase in average path length.

---

## 12. Known Limitations

1. **Offline Research Prototype:** Evaluated strictly offline on a single TUM RGB-D indoor office sequence; not validated on physical wheelchairs or real users.
2. **Ground-Truth Poses for Mapping:** Reconstruction and accessibility mapping rely on motion-capture poses rather than live SLAM/odometry, which exhibits `0.964 m` ATE RMSE at `step = 9`.
3. **Internal Evaluation Only:** ROC-AUC and 2D-vs-3D recall/F1 compare against internally derived 3D occupancy/floor-height heuristics rather than independent physical ground-truth accessibility labels.
4. **Heuristic Thresholds & Static Environment:** Wheelchair clearances (`0.80 / 0.90 / 1.20 m`) and vertical envelope `(0.15, 1.40) m` are modeled parameters; dynamic obstacles, surface friction, slopes, and turning radius kinematics are not modeled.
5. **Single-Scan Coverage:** Sampled `150` frames cover only part of the room smoothly, leaving `unknown` regions blocked and yielding `0` skeleton bottlenecks in `[0.50 m, 1.50 m)` on the TSDF grid.

---

## 13. Executing the Notebook

Open `CV_Endsem_final.ipynb` in Jupyter / VS Code using the `.venv` Python kernel and run all cells sequentially, or execute headlessly via `nbconvert`:

```powershell
.\.venv\Scripts\Activate.ps1
jupyter nbconvert --to notebook --execute --inplace CV_Endsem_final.ipynb
```

Generated figures, CSV tables, and the interactive 3D HTML map are saved under `outputs/fr1_room/`.
