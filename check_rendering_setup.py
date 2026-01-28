#!/usr/bin/env python
"""Diagnostic script to check 3D rendering setup"""
import os
import sys

print("=" * 70)
print("3D Rendering Setup Diagnostic")
print("=" * 70)

# Check 1: DISPLAY environment variable
print("\n1. Checking DISPLAY environment variable...")
display = os.environ.get("DISPLAY")
if display:
    print(f"   ✓ DISPLAY is set: {display}")
else:
    print("   ✗ DISPLAY is NOT set (Xvfb may not be running)")

# Check 2: PYOPENGL_PLATFORM
print("\n2. Checking PYOPENGL_PLATFORM...")
platform = os.environ.get("PYOPENGL_PLATFORM")
if platform:
    print(f"   ✓ PYOPENGL_PLATFORM is set: {platform}")
else:
    print("   ⚠ PYOPENGL_PLATFORM is NOT set (will use default)")

# Check 3: Xvfb availability
print("\n3. Checking Xvfb availability...")
import subprocess
try:
    result = subprocess.run(["which", "xvfb-run"], capture_output=True, text=True)
    if result.returncode == 0:
        print(f"   ✓ xvfb-run found: {result.stdout.strip()}")
    else:
        print("   ✗ xvfb-run NOT found")
except Exception as e:
    print(f"   ✗ Error checking xvfb-run: {e}")

# Check 4: Try importing pyrender
print("\n4. Testing pyrender import...")
try:
    # Set platform based on DISPLAY
    if "PYOPENGL_PLATFORM" not in os.environ:
        if display:
            os.environ["PYOPENGL_PLATFORM"] = "glx"
            print(f"   → Setting PYOPENGL_PLATFORM=glx (DISPLAY is set)")
        else:
            os.environ["PYOPENGL_PLATFORM"] = "egl"
            print(f"   → Setting PYOPENGL_PLATFORM=egl (no DISPLAY)")
    
    import pyrender
    print("   ✓ pyrender imported successfully")
except Exception as e:
    print(f"   ✗ Failed to import pyrender: {e}")
    sys.exit(1)

# Check 5: Try creating an OffscreenRenderer
print("\n5. Testing OffscreenRenderer creation...")
try:
    renderer = pyrender.OffscreenRenderer(viewport_width=100, viewport_height=100)
    print("   ✓ OffscreenRenderer created successfully!")
    renderer.delete()
    print("   ✓ Renderer deleted successfully")
except Exception as e:
    print(f"   ✗ Failed to create OffscreenRenderer: {e}")
    print(f"   Error type: {type(e).__name__}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

# Check 6: Test actual rendering
print("\n6. Testing actual rendering...")
try:
    import numpy as np
    import trimesh
    
    # Create a simple test mesh
    sphere = trimesh.creation.icosphere(subdivisions=1, radius=1.0)
    mesh = pyrender.Mesh.from_trimesh(sphere)
    
    # Create scene
    scene = pyrender.Scene()
    scene.add(mesh)
    
    # Create camera
    camera = pyrender.PerspectiveCamera(yfov=np.pi / 3.0, aspectRatio=1.0)
    camera_pose = np.eye(4)
    camera_pose[2, 3] = 3.0
    scene.add(camera, pose=camera_pose)
    
    # Render
    renderer = pyrender.OffscreenRenderer(viewport_width=200, viewport_height=200)
    color, depth = renderer.render(scene)
    renderer.delete()
    
    print(f"   ✓ Rendering successful! Output shape: {color.shape}")
    print("   ✓ 3D rendering is working correctly!")
except Exception as e:
    print(f"   ✗ Rendering test failed: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("\n" + "=" * 70)
print("All checks passed! 3D rendering should work.")
print("=" * 70)


