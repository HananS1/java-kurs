# Pixel-Baukasten (8-Bit Essen-Reihe)
- `render.py` – zeichnet 180x320-Pixel-Frames per Code (Gesicht, Chili, Zungen-Querschnitt, Labels). `python3 render.py frames`
- `font.py` – eigene 5x7-Pixelschrift (inkl. ÄÖÜ, °, ▶ = `}`)
- `music.py` – Chiptune per Code (Rechteck/Dreieck/Rauschen), 150 BPM
- SFX: nur vorhandene ElevenLabs-Dateien aus `audio/elevenlabs/`, per ffmpeg 8-Bit gemacht:
  `aresample=11025,acrusher=bits=8:mix=0.6:samples=2,aresample=44100`
- Export: `scale=1080:1920:flags=neighbor`, H.264 CRF16, AAC 192k, -15 LUFS
