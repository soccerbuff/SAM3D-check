#!/usr/bin/env python3
"""Direct test of renderer creation to see what's failing"""
import os
import sys

print("=" * 70)
print("Renderer Creation Diagnostic")
print("=" * 70)
print(f"\nDISPLAY: {os.environ.get('DISPLAY', 'not set')}")
print(f"PYOPENGL_PLATFORM: {os.environ.get('PYOPENGL_PLATFORM', 'not set')}")

try:
    import pyrender
    print("\n✓ pyrender imported successfully")
except Exception as e:
    print(f"\n❌ Failed to import pyrender: {e}")
    sys.exit(1)

# Test 1: Try with current PYOPENGL_PLATFORM
print("\n" + "=" * 70)
print("Test 1: With current PYOPENGL_PLATFORM setting")
print("=" * 70)
try:
    renderer = pyrender.OffscreenRenderer(100, 100)
    print("✓ SUCCESS: Created renderer with current settings")
    renderer.delete()
except Exception as e:
    print(f"❌ FAILED: {type(e).__name__}: {e}")

# Test 2: Remove PYOPENGL_PLATFORM (as SafeRenderer does)
print("\n" + "=" * 70)
print("Test 2: After removing PYOPENGL_PLATFORM")
print("=" * 70)
saved_platform = os.environ.pop("PYOPENGL_PLATFORM", None)
print(f"  Removed PYOPENGL_PLATFORM (was: {saved_platform})")
try:
    renderer = pyrender.OffscreenRenderer(100, 100)
    print("✓ SUCCESS: Created renderer after removing PYOPENGL_PLATFORM")
    renderer.delete()
except Exception as e:
    print(f"❌ FAILED: {type(e).__name__}: {e}")
    
    # Test 3: Try with explicit GLX if DISPLAY is set
    if os.environ.get("DISPLAY"):
        print("\n" + "=" * 70)
        print("Test 3: With explicit PYOPENGL_PLATFORM=glx (DISPLAY is set)")
        print("=" * 70)
        os.environ["PYOPENGL_PLATFORM"] = "glx"
        try:
            renderer = pyrender.OffscreenRenderer(100, 100)
            print("✓ SUCCESS: Created renderer with explicit GLX")
            renderer.delete()
        except Exception as e2:
            print(f"❌ FAILED: {type(e2).__name__}: {e2}")
        finally:
            os.environ.pop("PYOPENGL_PLATFORM", None)

# Restore
if saved_platform is not None:
    os.environ["PYOPENGL_PLATFORM"] = saved_platform

print("\n" + "=" * 70)
print("Diagnostic complete")
print("=" * 70)
