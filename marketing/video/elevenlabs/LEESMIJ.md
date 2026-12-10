# Stem via ElevenLabs voor de 4 nieuwe video's

1. Open ElevenLabs → Text to Speech. Kies het model **Eleven Multilingual v2** en een Nederlandse stem
   (rustig en vriendelijk). Gebruik voor alle 4 video's dezelfde stem.
2. Plak per video het blok uit `voiceover-teksten.txt` (alles tussen de streepjes).
   De `<break time="0.8s" />`-stukjes laten staan: daaraan ziet Claude waar een nieuwe zin begint.
3. Download als MP3 en zet hem in deze map met precies deze naam:
   - `sam2.mp3`
   - `kerst.mp3`
   - `ruilen.mp3`
   - `januari.mp3`
4. Zeg tegen Claude dat ze er staan. Claude legt de stem onder de video, zet elke zin op de juiste scène
   en maakt nieuwe `-stem.mp4`-versies (de oude Mac-stem-versies blijven bewaard).

## Vaste instellingen (zoals ingesteld in ElevenLabs op 11 dec)
- Stem: **Pauline**
- Model: Eleven Multilingual v2
- Snelheid: midden · Stabiliteit: iets onder het midden · Gelijkenis: hoog (ongeveer ¾) · Stijloverdrijving: geen
- Sprekerboost: aan · Uitvoer: MP3 44,1 kHz (128 kbps)
