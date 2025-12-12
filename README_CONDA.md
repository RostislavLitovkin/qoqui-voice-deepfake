# Voice Cloning with Coqui XTTS-v2 - Conda Setup Guide

This guide explains how to set up and run the voice cloning project using Conda (Anaconda/Miniconda).

## Prerequisites

- [Anaconda](https://www.anaconda.com/download) or [Miniconda](https://docs.conda.io/en/latest/miniconda.html) installed
- At least 4GB of free disk space
- Your voice recording saved as `voice.m4a`

## Step-by-Step Installation with Conda

### Step 1: Create a Conda Environment

Open Anaconda Prompt (Windows) or Terminal (macOS/Linux) and run:

```bash
# Create a new conda environment with Python 3.10
conda create -n voice-clone python=3.10 -y

# Activate the environment
conda activate voice-clone
```

### Step 2: Install FFmpeg via Conda

```bash
# Install FFmpeg (required for audio processing)
conda install -c conda-forge ffmpeg -y
```

### Step 3: Install PyTorch

**For GPU (NVIDIA CUDA):**
```bash
# Install PyTorch with CUDA 11.8 support
conda install pytorch torchvision torchaudio pytorch-cuda=11.8 -c pytorch -c nvidia -y
```

**For CPU-only:**
```bash
# Install PyTorch CPU version
conda install pytorch torchvision torchaudio cpuonly -c pytorch -y
```

### Step 4: Install Coqui TTS

```bash
# Install TTS library
pip install TTS
```

## Running the Script

### 1. Activate Your Environment

Every time you want to use the script, first activate the Conda environment:

```bash
conda activate voice-clone
```

### 2. Navigate to Project Directory

```bash
cd p:\programming\qoqui-voice-deepfake
```

### 3. Run the Voice Cloning Script

```bash
python voice_clone.py
```

## Complete Workflow Example

```bash
# Open Anaconda Prompt and run these commands:

# Activate the environment
conda activate voice-clone

# Navigate to project folder
cd p:\programming\qoqui-voice-deepfake

# Run the script
python voice_clone.py

# When done, deactivate environment (optional)
conda deactivate
```

## Verifying Installation

Check that everything is installed correctly:

```bash
# Activate environment
conda activate voice-clone

# Check Python version
python --version
# Should show: Python 3.10.x

# Check PyTorch
python -c "import torch; print(f'PyTorch: {torch.__version__}'); print(f'CUDA available: {torch.cuda.is_available()}')"

# Check FFmpeg
ffmpeg -version

# Check TTS
python -c "from TTS.api import TTS; print('TTS installed successfully')"
```

## Managing Your Conda Environment

### List All Environments
```bash
conda env list
```

### Deactivate Current Environment
```bash
conda deactivate
```

### Remove Environment (if needed)
```bash
conda env remove -n voice-clone
```

### Export Environment (for sharing)
```bash
conda activate voice-clone
conda env export > environment.yml
```

### Create from Environment File
```bash
conda env create -f environment.yml
```

## Troubleshooting

### Conda Command Not Found
Make sure Conda is added to your PATH or use Anaconda Prompt on Windows.

### CUDA Not Available
If you have an NVIDIA GPU but `torch.cuda.is_available()` returns False:
1. Check NVIDIA drivers are installed
2. Verify CUDA toolkit compatibility
3. Reinstall PyTorch with correct CUDA version

### Package Conflicts
If you encounter dependency conflicts:
```bash
# Remove and recreate environment
conda deactivate
conda env remove -n voice-clone
conda create -n voice-clone python=3.10 -y
conda activate voice-clone
# Then follow installation steps again
```

### TTS Installation Fails
Try installing with specific flags:
```bash
pip install --no-cache-dir TTS
```

## Environment.yml File (Optional)

You can create an `environment.yml` file for easier setup:

```yaml
name: voice-clone
channels:
  - pytorch
  - nvidia
  - conda-forge
  - defaults
dependencies:
  - python=3.10
  - pytorch
  - torchvision
  - torchaudio
  - pytorch-cuda=11.8
  - ffmpeg
  - pip
  - pip:
    - TTS
```

Save this as `environment.yml` and create the environment with:
```bash
conda env create -f environment.yml
conda activate voice-clone
```

## Advantages of Using Conda

✓ Easier environment management  
✓ FFmpeg installation included  
✓ Better package dependency resolution  
✓ Isolated from system Python  
✓ Easy to share and reproduce environments  
✓ Works well with PyTorch CUDA versions  

## Quick Reference

| Command | Description |
|---------|-------------|
| `conda activate voice-clone` | Activate environment |
| `conda deactivate` | Deactivate environment |
| `conda list` | List installed packages |
| `conda env list` | List all environments |
| `conda update --all` | Update all packages |

## Next Steps

After setup is complete:
1. Place your `voice.m4a` file in the project directory
2. Verify `script.txt` contains your desired text
3. Run `python voice_clone.py`
4. Find your output in `cloned_voice_output.wav`

For more details about the script functionality, see the main [README.md](README.md).
