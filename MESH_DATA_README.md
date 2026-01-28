# 3D Mesh Data Export and Visualization

The demo now saves 3D mesh data for each detected person, which you can visualize later in Colab or other environments.

## What Gets Saved

For each detected person in each image/frame, both `.npz` and `.json` files are saved containing:

- **`pred_vertices`**: 3D mesh vertices (N, 3) - the full 3D body mesh
- **`pred_keypoints_3d`**: 3D keypoints (70, 3) - 3D pose keypoints
- **`pred_keypoints_2d`**: 2D keypoints (70, 2) - 2D keypoints projected to image
- **`pred_cam_t`**: Camera translation (3,) - camera position
- **`focal_length`**: Focal length (float) - camera focal length
- **`faces`**: Mesh faces (F, 3) - triangle indices for mesh rendering
- **`bbox`**: Bounding box (4,) - detection bounding box
- **`body_pose_params`**: Body pose parameters
- **`hand_pose_params`**: Hand pose parameters
- **`shape_params`**: Body shape parameters
- **`scale_params`**: Scale parameters

## File Structure

After running the demo, you'll have:

```
sam_out/
├── frame_0001.jpg          # Visualization images
├── frame_0002.jpg
├── ...
└── mesh_data/              # 3D mesh data folder
    ├── frame_0001_person0.npz
    ├── frame_0001_person0.json  # JSON version of the same data
    ├── frame_0001_person1.npz   # If multiple people detected
    ├── frame_0001_person1.json
    ├── frame_0002_person0.npz
    ├── frame_0002_person0.json
    └── ...
```

## Loading in Python

### Loading NPZ files (recommended for Python/NumPy)

```python
import numpy as np

# Load mesh data
data = np.load('mesh_data/frame_0001_person0.npz', allow_pickle=True)

# Access the data
vertices = data['pred_vertices']      # 3D mesh vertices
keypoints_3d = data['pred_keypoints_3d']  # 3D keypoints
keypoints_2d = data['pred_keypoints_2d']  # 2D keypoints
faces = data['faces']                 # Mesh faces
focal_length = float(data['focal_length'])
cam_t = data['pred_cam_t']
```

### Loading JSON files (useful for web/JavaScript or other languages)

```python
import json
import numpy as np

# Load JSON data
with open('mesh_data/frame_0001_person0.json', 'r') as f:
    data = json.load(f)

# Access the data (already converted to lists)
vertices = np.array(data['pred_vertices'])      # Convert back to numpy array
keypoints_3d = np.array(data['pred_keypoints_3d'])
keypoints_2d = np.array(data['pred_keypoints_2d'])
faces = np.array(data['faces'])
focal_length = data['focal_length']
cam_t = np.array(data['pred_cam_t'])
```

## Visualizing in Colab

1. **Upload the notebook**: `visualize_mesh_data_colab.ipynb` to Google Colab

2. **Upload your mesh data**: 
   - Upload the `mesh_data/` folder, or
   - Mount Google Drive if you stored files there

3. **Run the cells** to visualize:
   ```python
   mesh_data = load_mesh_data('frame_0001_person0.npz')
   visualize_mesh_with_keypoints(
       mesh_data['vertices'],
       mesh_data['faces'],
       mesh_data['keypoints_3d'],
       mesh_data['keypoints_2d']
   )
   ```

## Alternative: Use trimesh for Interactive 3D

```python
import trimesh
import numpy as np

# Load data
data = np.load('frame_0001_person0.npz', allow_pickle=True)
vertices = data['pred_vertices']
faces = data['faces']

# Create mesh
mesh = trimesh.Trimesh(vertices=vertices, faces=faces)

# Export to OBJ/PLY for use in Blender, MeshLab, etc.
mesh.export('body_mesh.obj')

# Or visualize interactively (works in Jupyter/Colab)
mesh.show()
```

## Export Formats

You can export the mesh to various formats:

- **OBJ**: `mesh.export('mesh.obj')` - Works in Blender, MeshLab, etc.
- **PLY**: `mesh.export('mesh.ply')` - Common 3D format
- **STL**: `mesh.export('mesh.stl')` - For 3D printing

## Notes

- Each `.npz` and `.json` file contains data for **one person** in **one frame**
- If multiple people are detected, you'll get multiple files per frame (e.g., `frame_0001_person0.npz`, `frame_0001_person0.json`, `frame_0001_person1.npz`, `frame_0001_person1.json`)
- The mesh data is in **camera coordinates** (relative to the camera)
- Use `pred_cam_t` and `focal_length` to project 3D points back to 2D image space
- **NPZ format**: Binary compressed format, smaller file size, faster to load in Python
- **JSON format**: Human-readable text format, easy to parse in any language (JavaScript, C++, etc.), larger file size


