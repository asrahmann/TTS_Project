# CPU-Based Voice Cloning Exploration

This project is an exploration of open-source, CPU-based Text-to-Speech (TTS) models for the purpose of voice cloning. It documents the process of starting with a simple script and attempting to improve voice quality while working within the limitations of a CPU-only environment.

## Features

*   Takes a text input from the user.
*   Uses a reference audio file to clone a voice.
*   Outputs a `.wav` file with the synthesized speech.
*   Easily configurable to switch between different TTS models available in the Coqui TTS library.

## Setup & Usage

### Prerequisites

*   Python 3.11+
*   A C-based compiler (e.g., GCC, Clang)
*   `espeak-ng` (for phonemizer support)

**On Arch Linux (and derivatives like CachyOS):**
```bash
sudo pacman -Syu espeak-ng
```

**On Debian/Ubuntu:**
```bash
sudo apt-get update
sudo apt-get install espeak-ng
```

### Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repository-url>
    cd <your-repository-name>
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv
    source .venv/bin/activate
    ```

3.  **Install the required dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

### Running the Script

1.  Place your reference audio file (a short, clear recording of the voice you want to clone) in the `voice_file/` directory. Update the `speaker_wav` path in `tts_script.py` if necessary.

2.  Run the script:
    ```bash
    python tts_script.py
    ```

3.  Enter the text you want to convert to speech when prompted. The output `.wav` file will be saved in the `voice_file/output/` directory.

## Project Journey & Challenges

This project started as a simple script using the `coqui/XTTS-v2` model. While functional, the goal was to improve the naturalness and human-like quality of the cloned voice.

1.  **Initial Model (`xtts_v2`):** The first model worked but the voice quality was not as high as desired.

2.  **Exploring `VITS`:** The next attempt involved switching to `tts_models/en/vctk/vits`, a model known for high quality. This led to two challenges:
    *   A runtime dependency on `espeak-ng`, which had to be installed system-wide.
    *   A `TypeError: conv1d()` error, indicating a deeper incompatibility between how the model was configured and the use of a `speaker_wav` file for zero-shot cloning.

3.  **Pivoting to `YourTTS`:** To resolve the `VITS` error, the project was pivoted to `tts_models/multilingual/multi-dataset/your_tts`, another model designed for zero-shot TTS. This model was more stable on the CPU but the voice output was still not as realistic as desired.

### Conclusion

This exploration highlighted a key reality in the current landscape of AI-driven TTS: while CPU-based models are accessible and functional, achieving state-of-the-art, highly realistic voice cloning is computationally expensive and practically requires GPU acceleration.

## Future Work

*   **Migrate to a GPU Environment:** The clear next step is to adapt this script for a cloud-based GPU service like **Google Colab**. This would allow for the use of more advanced models that are too demanding for a local CPU.
*   **Build a Web Interface:** The script could be wrapped in a simple web application using a framework like Flask or FastAPI, allowing users to upload their own reference audio and type text through a browser.
