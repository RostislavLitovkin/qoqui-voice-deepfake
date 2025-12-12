# Voice Cloning with Coqui XTTS-v2

This project uses Coqui XTTS-v2 to clone your voice and generate speech from a text script.

## Requirements

- Python 3.9 or higher
- FFmpeg (for audio processing)
- At least 4GB of free disk space (for the model)
- GPU recommended but not required (CPU will work, just slower)

## Installation

### Step 1: Install FFmpeg

**Windows:**
```bash
# Using Chocolatey (if installed)
choco install ffmpeg

# Or download from: https://ffmpeg.org/download.html
# Add ffmpeg to your PATH
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt update
sudo apt install ffmpeg
```

### Step 2: Install Python Dependencies

```bash
# Create a virtual environment (recommended)
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install TTS library
pip install TTS

# If you have a NVIDIA GPU, install CUDA-enabled PyTorch
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# For CPU-only (if no GPU)
pip install torch torchvision torchaudio
```

## Usage

### Prepare Your Files

1. **voice.m4a** - Your reference voice recording
   - Should be 5-30 seconds long
   - Clear audio quality (no background noise)
   - Single speaker only
   - Natural speech (not reading/monotone)

2. **script.txt** - The text you want to synthesize
   - Already included in this project

### Run the Script

```bash
python voice_clone.py
```

The script will:
1. Load the XTTS-v2 model (downloads on first run ~2GB)
2. Read your reference voice from voice.m4a
3. Read the text from script.txt
4. Generate cloned voice audio
5. Save the output as `cloned_voice_output.wav`

## Expected Output

```
Loading Coqui XTTS-v2 model...
This may take a few minutes on first run as the model downloads.
Using device: cuda

Reading script from: script.txt
Script length: 670 characters
Reference audio: voice.m4a

Generating cloned voice audio...
This may take a while depending on script length...

✓ Success! Audio saved to: cloned_voice_output.wav
```

## Customization

You can modify the script to change:

- **Language**: Edit the `language` parameter in `tts.tts_to_file()` (supports: en, es, fr, de, it, pt, pl, tr, ru, nl, cs, ar, zh-cn, ja, ko)
- **Output filename**: Change the `OUTPUT_FILE` variable
- **Reference audio**: Change the `REFERENCE_AUDIO` variable

## Troubleshooting

### Model Download Issues
If the model fails to download, you can manually download it from HuggingFace and place it in your TTS models directory.

### Audio Quality Issues
- Use higher quality reference audio
- Ensure reference audio is at least 5 seconds
- Remove background noise from reference audio
- Try re-recording your reference with better equipment

### Memory Errors
- Close other applications
- Use shorter text chunks
- If using CPU, be patient as it takes longer

### FFmpeg Not Found
Make sure FFmpeg is installed and in your system PATH. Test by running:
```bash
ffmpeg -version
```

## Technical Details

- **Model**: XTTS-v2 (Multilingual Text-to-Speech with Voice Cloning)
- **Model Size**: ~2GB download
- **Languages**: 16+ languages supported
- **Voice Cloning**: Zero-shot (no training required)
- **Performance**: 
  - GPU: ~2-5 seconds per sentence
  - CPU: ~10-30 seconds per sentence

## Notes

- First run will take longer due to model download
- XTTS-v2 works best with clear, high-quality reference audio
- The model is zero-shot, meaning no fine-tuning is required
- Output quality depends heavily on reference audio quality

## License

This project uses Coqui TTS which is licensed under MPL 2.0.
XTTS-v2 model: https://huggingface.co/coqui/XTTS-v2

## Resources

- [Coqui TTS GitHub](https://github.com/coqui-ai/TTS)
- [XTTS-v2 Model Card](https://huggingface.co/coqui/XTTS-v2)
- [TTS Documentation](https://tts.readthedocs.io/)
