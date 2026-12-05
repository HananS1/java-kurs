# TikTok-Baukasten (JOBROULETTE & Co.)

Dauerhafter Speicher für alles, was in einer Claude-Sitzung gebaut wurde.
Der Server wird nach jeder Sitzung gelöscht – dieser Ordner nicht.

- `masterprompt/` – TikTok-Masterprompt V17 (PDF + HTML). Diesen in jeden neuen Chat schicken.
- `blender/` – 3D-Szenen (Röhren-Karussell, Gasse, Ratten, Stadtflug), Zusammensetzen, Render-Warteschlange.
- `html/` – Text-/Untertitel-Ebenen, Bild-für-Bild-Renderer, Tonmischung, Wort-Timings.
- `audio/elevenlabs/` – bezahlte ElevenLabs-Stimmen und Soundeffekte (wiederverwenden statt neu erzeugen).
- `fonts/` – Montserrat (OFL), Anton, Cinzel.
- `figs/` – gemeinfreie Stiche und freigestellte Figuren.
- `tools/` – PDF-Erzeugung, Freisteller, Stimm-Analyse, Wikimedia-Suche.

Schnellstart Server: `apt-get install -y blender xvfb && Xvfb :99 & export DISPLAY=:99` – Details im Masterprompt, Anhang A.
