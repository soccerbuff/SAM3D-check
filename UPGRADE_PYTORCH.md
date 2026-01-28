# How to Upgrade PyTorch to 2.2.0+

The MHR TorchScript model requires PyTorch 2.2.0+ to load properly.

## Option 1: Using pip (Recommended)

First, upgrade pip:
```bash
python -m pip install --upgrade pip
```

Then install PyTorch 2.2.0+:
```bash
# For CUDA 12.1
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu121

# Or for CUDA 11.8
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118

# Or CPU only
pip install torch torchvision
```

## Option 2: Using conda (if using conda environment)

```bash
conda activate sam3d_env
conda install pytorch torchvision pytorch-cuda=12.1 -c pytorch -c nvidia
```

## Option 3: Check PyTorch website

Visit https://pytorch.org/get-started/locally/ and select your configuration to get the exact command.

## Verify Installation

After upgrading, verify:
```bash
python -c "import torch; print(f'PyTorch version: {torch.__version__}'); print('Has UInt32Storage:', hasattr(torch, 'UInt32Storage'))"
```

You should see PyTorch 2.2.0 or higher, and `Has UInt32Storage: True`.

