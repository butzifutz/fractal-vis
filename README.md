# fractal-vis

Endloser Mandelbrot-Zoom, der auf Musik reagiert. Läuft komplett im Browser (WebGL2), eine einzige `index.html`.

**Live:** https://butzifutz.github.io/fractal-vis/

## Bedienung

- **▶ Demo-Song**: live im Browser erzeugter Track (124 BPM, ca. 3 Min., Intro → Build → Drop → Break → Drop)
- **♪ Musik laden**: Audiodatei wählen, oder **Mikrofon** einschalten und Musik daneben laufen lassen
- **Ziel**: Seepferdchen-Spirale, Krone, Dendrit
- **Qualität**: Schnell / Mittel / Scharf (Renderauflösung 50 / 75 / 100 %)
- **Tempo** und **Reaktion auf Musik** als Regler
- Aufs Bild tippen blendet die Bedienung aus

## Wie es funktioniert

- **Ziele** sind Misiurewicz-Punkte: Sie liegen exakt auf dem Rand der Mandelbrot-Menge und sind selbstähnlich, man kann also beliebig tief hineinzoomen. Sie wurden mit 80 Stellen per Newton-Verfahren berechnet (`tools/`).
- **Perturbation**: Die Referenzbahn des Zielpunkts ist vorberechnet und wird ab der Vorperiode periodisch wiederholt. Die GPU rechnet pro Pixel nur die Abweichung δ in float32 (mit Rebasing gegen Glitches). Damit sind Zoomtiefen bis ca. 10³⁰ möglich, ganz ohne Double.
- **Iterationen** wachsen mit der Tiefe, etwa um p·ln10/ln|λ| je Zehnerpotenz (λ = Multiplikator des Zyklus).
- **Musik** (Web Audio): Lautstärke bestimmt das Zoomtempo, Bass-Beats geben Schub, einen Lichtblitz und einen Farbsprung, der spektrale Schwerpunkt steuert die Drehung.
- An der Präzisionsgrenze zoomt die Ansicht heraus und wechselt zum nächsten Ziel.

## Ideen

- Exponentielle Karte, um schon gerechnete Pixel wiederzuverwenden
- Mehr Ziele, Wechsel zwischen ihnen an Songteilen
- Skalierte Deltas für Tiefen über 10³⁰
- Native Android-App, Systemaudio per AudioPlaybackCapture
