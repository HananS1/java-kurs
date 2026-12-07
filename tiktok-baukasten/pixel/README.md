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

## Clean-Version (22 s, Stil wie Referenz "How Skin Tan Work")
- `render3.py` (270x480, x4): Wiese als Umgebung → Biss → Zungen-Oberfläche → Querschnitt (Zellen, Basalschicht, Fasern, Blutgefäß, Nervenenden mit TRPV1) → Umgebung (Milch) → Querschnitt (Casein lockt Capsaicin an) → Zeitraffer, Loop. Kleine Labels mit dünner Linie, Tempo-Tag oben links, Glitch-Übergänge. Schreibt `events.json` für Sound-Sync.
- `audio3.py EL_DIR events.json out.wav`: 150-BPM-Chiptune mit Kick + Bass, 8-Bit-Pieps per Code an jedem Ereignis, ElevenLabs-Dateien (crack, clack, whoosh, hit) 8-Bit gefiltert.
- `audio4.py EL_DIR events.json out.wav`: Sound pro Gebiet. Außen: helle, weiche Chiptune + Wind + Vögel. Zunge: nass/squishy. Innen: gedämpft (Herzschlag, tiefe Drone ~110 Hz, Musik tiefpassgefiltert), Drone steigt beim Brennen. SFX weich: Tropfen-„plip“, „bloop“, aufsteigende Pentatonik-„plings“ beim Einfangen, weiche Übergangs-Whooshes. ElevenLabs nur für Biss, Kauen, Zoom, Schlucken.
- `audio5.py` (aktueller Stand): Gebiets-Sound aus audio4 + 8-Bit-Pieps (Rechteck) aus v3 für JEDE Bewegung (reinfallen, landen, andocken, rausfliegen, einfangen, Krümel, Nervenimpulse, Gefäß). Alle Töne in A-Moll-Pentatonik = passend zur Hintergrundmusik; innen leicht gedämpft (Tiefpass 2,6 kHz).
- `audio6.py` (aktuell): Hintergrundmusik = Track aus Chili-8bit-Clean (audio3), innen auf ~32 % leiser + zweite Innen-Ebene (Herzschlag, Drone) daneben; Pixel-Sounds für jede Bewegung aus audio5, auf die Musik gestimmt.

## Chili-Reise (38 s) – aktueller Stand
- `render5.py frames` (nutzt render3/render4-Teile): Wiese/Biss → Zungen-Zellen (Capsaicin dockt an TRPV1) → Membran-Nahaufnahme (Tor auf, Ca2+/Na+) → Gehirn („über 43 °C“) → Wiese (Schwitzen, Tränen, Milch, Schlucken) → Körperkarte (Speiseröhre, Magen/Säure, Dünndarm → Blut → Leber, Dickdarm, Ausgang) → Zeitraffer 24 Std, Loop. Schreibt `events.json` (Ereignisse + Gebiete).
- `audio7.py EL_DIR frames/events.json out.wav`: Clean-Musik (innen auf 32 % geduckt) + eigene Ebene je Gebiet (Mund: Herzschlag/Drone, Membran: Schimmer, Gehirn: Brummen/Knistern, Darm: Gluckern) + 8-Bit-Pieps für jede Bewegung (A-Moll-Pentatonik). ElevenLabs: Biss, Kauen, Zoom, Schlucken.
- Quellen: Caterina 1997 (TRPV1); Nolden/Lenart/Hayes 2019 (Milch); Rollyson et al. 2014 (Aufnahme Magen/Dünndarm, Abbau Leber).

## FINAL (render6 + audio8)
- Safe-Zone für TikTok (Labels y≥44, nichts unten), Hook-Text 0–1,7 s, nahtloser Loop (Chili Start = Ende), Kamera-Wackeln + Bass-Schlag (ElevenLabs boom) bei Biss / Tor auf / Gehirn / Ausgang, Feuer-Atem + Ohren-Dampf, Funken beim Andocken, Vignette innen.
- Ablauf: `python3 render6.py frames && python3 audio8.py ../audio/elevenlabs frames/events.json raw.wav` → loudnorm -15 LUFS → ffmpeg scale 1080x1920 neighbor.
- `audio10.py` (aktuell, ASMR): Stereo, weiche 8-Bit-Töne (gestufte Dreieckswelle), jeder Ton = Akkordton der laufenden Musik (Am-Am-C-G) und auf das 16tel-Raster der Musik gesetzt; Kauen/Knuspern/Schlucken vorne, Musik unverändert (außen 85 %, innen 30 %), Pan links/rechts pro Ereignis.
- `audio11.py` (aktuell): wie audio10, aber weniger Bass (Kick/Bass leiser, Musik-Hochpass ab ~90–200 Hz, Herzschlag/Drones höher+leiser). Bassanteil 82 % → 38 %.
- `branding/profil.py` → Profilbild.png (Pixel-Magen-Maskottchen mit Chili, 64x64 → 1024).
- `render7.py` (aktuell): einfache Labels nach LEITLINIE.md + MERKE-Karte am Ende. Ton: mix aus audio11.
- `audio12.py` (aktuell): wie audio11, aber OHNE Rauschen (keine Rausch-Teppiche, kein Knistern, Übergänge/Feuer als weiche Töne). Kanal-Inhaber mag kein Rauschen!
- `audio13.py` (aktuell): pro Abschnitt eigene, ähnliche, sanfte Musik (gleiches Tempo, Akkordfolgen: Wiese Am-F-C-G, Zunge Am-Em-F-C, Membran F-C-G-Am Pad, Gehirn Dm-Am-F-G, Wiese2 C-G-Am-F, Darm Am-G-F-G, Ende = Anfang für Loop), weiche Überblendung; Pixel-SFX folgen dem Akkord des Abschnitts. Danach: volume +3 dB für 0–12,2 s, loudnorm.
- `audio14.py` (aktuell): RUHIGE Pixel-Musik (keine Rechteckwellen, keine schnellen Arpeggios; weiches Pad + langsamer Bass + 2–4 lange Melodietöne pro Takt mit Echo), Akkorde pro Abschnitt wie audio13. Deutlich weniger Pieps (keine Nerven-Ticks, Ionen/Fallen/Krümel ausgedünnt). Kanal-Inhaber: schnelles hohes Piepen nervt!

## audio15.py – Spiel-Pixelmusik (Chili-8bit-Spielmusik.mp4)
- Klingt sofort nach Pixelspiel: weiche Pulse-Melodie (NES-Stil), Dreieck-Bass mit Oktav-Sprung, Start-Jingle in Sekunde 0.
- ASMR-weich: Tiefpass 1900 Hz, innen im Körper langsamer (Viertel statt Achtel).
- Leiser: −18 LUFS statt −15 (Wunsch Nutzer).

## audio16.py – Mehr Pixel, Musik reagiert (Chili-8bit-MehrPixel.mp4)
- Pixeliger: 25%-Pulse-Melodie, Chiptune-Arpeggio in Mittellage, Pixel-Drums ohne Rauschen.
- Musik leiser als die Effekte (×0.7), Gesamt −18 LUFS, Hochpass 110 Hz (wenig Bass).
- Musik reagiert: Bei viel Action werden Arpeggio + Drums lauter; vor jedem Abschnittswechsel ein kurzer Pixel-Übergang.
- Effekte als Spiel-Sounds: Andocken = Münze, Fliegen = Sprung, Einfangen = Power-up, Alarm = 4-Ton-Warnung. Alle Töne aus dem laufenden Akkord, im Takt.
- Abmischen: highpass=f=110:poles=2 (2x) → loudnorm I=-18 → volume 2.4dB + alimiter 0.79

## audio17.py – Spielwelten pro Abschnitt (Chili-8bit-Spielwelten.mp4)
- Gleiche Instrumente + Tempo, aber jede Abteilung eine andere Spielmusik-Kategorie:
  Wiese = Oberwelt, Zunge = Höhle, Membran = Unterwasser, Gehirn = Rätsel, Wiese 2 = Dorf, Darm = Reise, Ende = Oberwelt (Loop).
- Gesamt −21 LUFS (Wunsch: leiser). Mastering: highpass 110 (2x) → loudnorm I=-21 → volume 1.9dB + alimiter 0.7
