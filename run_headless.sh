#!/bin/bash
# Script to run SAM 3D Body in headless environment with proper EGL setup

# Set environment variables for headless EGL rendering
export PYOPENGL_PLATFORM=egl
export EGL_PLATFORM=surfaceless
export __EGL_VENDOR_LIBRARY_FILENAMES=/usr/share/glvnd/egl_vendor.d/10_nvidia.json

# Alternative: Use software rendering if EGL doesn't work
# export PYOPENGL_PLATFORM=osmesa

# Run the demo
python demo.py "$@"

