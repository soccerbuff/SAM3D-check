#!/bin/bash
# Script to run SAM 3D Body with proper 3D rendering support

cd /home/harsh/Nalin/sam-3d-body

# Use Xvfb with GLX (not EGL) for 3D rendering
xvfb-run -a -s "-screen 0 1920x1080x24" \
  python demo.py \
    --image_folder ../out1 \
    --output_folder sam_out \
    --checkpoint_path ./checkpoints/sam-3d-body-dinov3/model.ckpt \
    --mhr_path ./checkpoints/sam-3d-body-dinov3/assets/mhr_model.pt \
    --detector_name yolov8 \
    --yolov8_weights /home/harsh/Nalin/best.pt \
    --bbox_thresh 0.5


