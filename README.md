# AirSim Full Project - Stereo Reconstruction + SLAM + YOLO + Autonomy + Meshroom

This package contains code and helper scripts to run a software-only prototype that integrates:
- Stereo image capture from AirSim
- Two-view reconstruction pipeline (feature matching, triangulation)
- SLAM bridge (ORB-SLAM3 folder-mode helper)
- Obstacle detection using YOLOv8 (Ultralytics)
- Simple reactive autonomy (avoidance + waypoint mission)
- Meshroom helper script to prepare images for high-quality offline reconstruction

## Quick overview of included files/folders
- `airsim_capture.py` : capture synchronized stereo images from AirSim (front_left/front_right)
- `settings.json` : sample AirSim settings -> place in `Documents/AirSim/settings.json`
- `pipeline/` : core stereo reconstruction pipeline (as in previous package)
- `slam/` : SLAM bridge helper scripts to feed ORB-SLAM3 in folder/dataset mode, plus ROS note
- `vision/` : YOLOv8 obstacle detector + distance estimator
- `autonomy/` : simple autonomy modules (mission manager + reactive avoidance)
- `meshroom/` : script to prepare captured images for Meshroom and example CLI call
- `scripts/` : run scripts for capture, pipeline, slam, vision, autonomy
- `requirements.txt` : Python dependencies

## Requirements (high-level)
- Python 3.8+
- AirSim running (Unreal). See https://github.com/microsoft/airsim
- ORB-SLAM3 built (C++) for SLAM (optional but recommended). See ORB-SLAM3 repo.
- Meshroom (AliceVision) installed for offline dense reconstruction (optional).
- GPU recommended for YOLOv8 (Ultralytics) for speed.

## Install python deps
```
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Quick test flow
1. Start AirSim (Unreal/Unity) with multirotor scene.
2. Put `settings.json` into `Documents/AirSim/settings.json`.
3. Capture images:
   ```bash
   python airsim_capture.py --out images --n 50
   ```
4. Run pipeline:
   ```bash
   python scripts/run_pipeline.py --img_folder images --out output
   ```
5. Optional: Run SLAM (folder mode):
   ```bash
   python scripts/run_slam_folder_mode.py --img_folder images --orb_vocab /path/to/ORBvoc.txt --orb_slam_bin /path/to/ORB_SLAM3_stereo
   ```
6. Run YOLO detector + autonomy (in parallel):
   ```bash
   python scripts/run_yolo_autonomy.py --img_folder images
   ```
7. Prepare Meshroom dataset:
   ```bash
   python meshroom/prepare_images_for_meshroom.py --img_folder images --out meshroom_input
   # Then run Meshroom GUI or CLI on meshroom_input
   ```

At the end you'll get `output/pointcloud.ply` and SLAM maps (if ORB-SLAM3 used) and a Meshroom-ready folder for dense textured mesh creation.

