# fractal-vis

Endloser Mandelbrot-Zoom, der auf Musik reagiert. Läuft komplett im Browser (WebGL2), eine einzige `index.html`.

**Live:** https://butzifutz.github.io/fractal-vis/

## Bedienung

- **▶ Demo-Song**: live im Browser erzeugter Track (124 BPM, ca. 3 Min., Intro → Build → Drop → Break → Drop)
- **♪ Musik laden**: Audiodatei wählen, oder **Mikrofon** einschalten und Musik daneben laufen lassen
- **Startpunkt**: Seepferdchen-Spirale, Krone, Dendrit
- **Ins Bild tippen**: Die nächste Mini-Mandelbrot am getippten Punkt wird neues Ziel, danach geht die automatische Kette von dort weiter
- **◐** oben rechts blendet die Bedienung aus, **ⓘ** öffnet Hintergrundinfos (Menge, Farben, Genauigkeit, Misiurewicz-Punkte, Mini-Mandelbrots, Musik, Grenzen)
- **Qualität**: Auto (regelt die Renderauflösung auf ~30 fps) oder fest Schnell / Mittel / Scharf (50 / 75 / 100 %)
- **Tempo** und **Reaktion auf Musik** als Regler

## Wie es funktioniert

- **Ziele** sind Misiurewicz-Punkte: Sie liegen exakt auf dem Rand der Mandelbrot-Menge und sind selbstähnlich, man kann also beliebig tief hineinzoomen. Sie wurden mit 80 Stellen per Newton-Verfahren berechnet (`tools/`).
- **Perturbation**: Die Referenzbahn des Zielpunkts ist vorberechnet und wird ab der Vorperiode periodisch wiederholt. Die GPU rechnet pro Pixel nur die Abweichung δ in float32 (mit Rebasing gegen Glitches). Damit sind Zoomtiefen bis ca. 10³⁰ möglich, ganz ohne Double.
- **Iterationen** wachsen mit der Tiefe, etwa um p·ln10/ln|λ| je Zehnerpotenz (λ = Multiplikator des Zyklus).
- **Musik** (Web Audio): Lautstärke bestimmt das Zoomtempo, Bass-Beats geben Schub, einen Lichtblitz und einen Farbsprung, der spektrale Schwerpunkt steuert die Drehung.
- **Ziel-Kette**: Nach einer Spiralphase am Startpunkt sucht ein Web Worker die nächste Mini-Mandelbrot (Ball-Methode für die Periode, Newton in 220-Bit-Festkomma-BigInt für den Kern, Größe und Drehung aus den Ableitungen). Bei jeder Mini-Mandelbrot wird eine Stelle der großen Menge (Seepferdchen-Tal, Elefanten-Tal, Krone, Doppelspirale, Antenne …) auf die Kopie übertragen und dort die nächste gesucht. Welche Stelle, hängt mit von der Klangfarbe ab.
- **Sackgassen**: Würde die nächste Periode das Iterationsbudget sprengen (> 5000) oder ist nichts zu finden, zoomt die Ansicht eine Ebene heraus und wählt ein dort noch nicht versuchtes Tal. Nach drei Sackgassen auf einer Ebene geht es eine weitere Ebene hoch; erst ganz oben oder an der Genauigkeitsgrenze (10³⁰) beginnt eine neue Reise.

## Ideen

- Exponentielle Karte, um schon gerechnete Pixel wiederzuverwenden
- Wechsel der Ziele an Songteilen ausrichten (Drop = Ankunft)
- Skalierte Deltas für Tiefen über 10³⁰
- Native Android-App, Systemaudio per AudioPlaybackCapture
