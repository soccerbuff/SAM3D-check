# Fix Headless Rendering Issues

The OpenGL/EGL error occurs because the system can't initialize hardware rendering in a headless environment.

## Solution 1: Use Virtual Display (Recommended - Easiest)

Install and use Xvfb (virtual X display):

```bash
# Install Xvfb
sudo apt-get update
sudo apt-get install xvfb

# Run with virtual display
xvfb-run -a -s "-screen 0 1920x1080x24" python demo.py \
    --image_folder ../out1 \
    --output_folder sam_out \
    --checkpoint_path ./checkpoints/sam-3d-body-dinov3/model.ckpt \
    --mhr_path ./checkpoints/sam-3d-body-dinov3/assets/mhr_model.pt \
    --detector_name yolov8 \
    --yolov8_weights /home/harsh/Nalin/best.pt
```

## Solution 2: Install OSMesa (Software Rendering)

```bash
# Install OSMesa libraries
sudo apt-get update
sudo apt-get install libosmesa6-dev

# Then set environment variable before running
export PYOPENGL_PLATFORM=osmesa
python demo.py [your arguments]
```

## Solution 3: Use EGL with Proper Setup

If you have NVIDIA GPU and proper drivers:

```bash
export PYOPENGL_PLATFORM=egl
export EGL_PLATFORM=surfaceless
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json

python demo.py [your arguments]
```

## Quick Test

Try Solution 1 first (Xvfb) - it's the most reliable for headless environments.

