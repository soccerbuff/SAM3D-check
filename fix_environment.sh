#!/bin/bash
# Script to fix NumPy version in conda environment

echo "Fixing NumPy version in sam3d_env environment..."
echo "Please run this script with: bash fix_environment.sh"

# Activate conda environment
source $(conda info --base)/etc/profile.d/conda.sh
conda activate sam3d_env

# Uninstall NumPy 2.x
echo "Uninstalling NumPy 2.x..."
pip uninstall numpy -y

# Install NumPy 1.x
echo "Installing NumPy < 2.0..."
pip install "numpy<2"

# Verify installation
echo "Verifying NumPy version..."
python -c "import numpy; print(f'NumPy version: {numpy.__version__}')"

echo "Done! NumPy should now be compatible."

