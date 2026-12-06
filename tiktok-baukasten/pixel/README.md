# Pixel-Baukasten (8-Bit Essen-Reihe)
- `render.py` – zeichnet 180x320-Pixel-Frames per Code (Gesicht, Chili, Zungen-Querschnitt, Labels). `python3 render.py frames`
- `font.py` – eigene 5x7-Pixelschrift (inkl. ÄÖÜ, °, ▶ = `}`)
- `music.py` – Chiptune per Code (Rechteck/Dreieck/Rauschen), 150 BPM
- SFX: nur vorhandene ElevenLabs-Dateien aus `audio/elevenlabs/`, per ffmpeg 8-Bit gemacht:
  `aresample=11025,acrusher=bits=8:mix=0.6:samples=2,aresample=44100`
- Export: `scale=1080:1920:flags=neighbor`, H.264 CRF16, AAC 192k, -15 LUFS

## Detail-Version (21 s, wie die Vorlage)
- `render2.py` (nutzt `pixlib.py`): Biss → Zunge/Nervenenden → Membran + TRPV1 (Capsaicin dockt, Ionen strömen) → Trigeminus → Gehirn „über 43 °C“ → Körper-Reaktion → Wasser vs. Milch (Casein) → GELÖSCHT, Loop.
- `music21.py` → music21.wav, `mix21.py` → mix21.wav (nur vorhandene ElevenLabs-SFX, 8-Bit gefiltert)
- Quellen: Caterina et al. 1997 (Nature, TRPV1 ~43 °C); Nolden, Lenart & Hayes 2019 (Physiology & Behavior, Milch lindert Capsaicin-Brennen)
