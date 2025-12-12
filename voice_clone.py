import torch
from TTS.api import TTS
import os

def clone_voice(reference_audio_path, script_path, output_path="output.wav"):
    """
    Clone voice using Coqui XTTS-v2 model.
    
    Args:
        reference_audio_path: Path to your voice sample (voice.wav)
        script_path: Path to the script text file (script.txt)
        output_path: Path where the generated audio will be saved
    """
    
    print("Loading Coqui XTTS-v2 model...")
    print("This may take a few minutes on first run as the model downloads.")
    
    # Initialize TTS with XTTS-v2
    # Get device
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Using device: {device}")
    
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2").to(device)
    
    # Read the script
    print(f"\nReading script from: {script_path}")
    with open(script_path, 'r', encoding='utf-8') as f:
        text = f.read().strip()
    
    print(f"Script length: {len(text)} characters")
    print(f"Reference audio: {reference_audio_path}")
    
    # Check if reference audio exists
    if not os.path.exists(reference_audio_path):
        raise FileNotFoundError(f"Reference audio file not found: {reference_audio_path}")
    
    # Generate speech with voice cloning
    print(f"\nGenerating cloned voice audio...")
    print("This may take a while depending on script length...")
    
    tts.tts_to_file(
        text=text,
        speaker_wav=reference_audio_path,
        language="cs",  # Change to your language if needed
        file_path=output_path
    )
    
    print(f"\n✓ Success! Audio saved to: {output_path}")
    return output_path


if __name__ == "__main__":
    # Configuration
    REFERENCE_AUDIO = "voice.wav"
    SCRIPT_FILE = "script.txt"
    OUTPUT_FILE = "cloned_voice_output.wav"
    
    # Check if files exist
    if not os.path.exists(REFERENCE_AUDIO):
        print(f"Error: Reference audio file '{REFERENCE_AUDIO}' not found!")
        print("Please ensure voice.wav is in the same directory as this script.")
        exit(1)
    
    if not os.path.exists(SCRIPT_FILE):
        print(f"Error: Script file '{SCRIPT_FILE}' not found!")
        print("Please ensure script.txt is in the same directory as this script.")
        exit(1)
    
    # Run voice cloning
    try:
        clone_voice(REFERENCE_AUDIO, SCRIPT_FILE, OUTPUT_FILE)
    except Exception as e:
        print(f"\n✗ Error occurred: {str(e)}")
        print("\nTroubleshooting tips:")
        print("1. Make sure you have ffmpeg installed")
        print("2. Check that voice.wav is a valid audio file")
        print("3. Ensure you have enough disk space")
        print("4. Try using a shorter reference audio (5-10 seconds is ideal)")
