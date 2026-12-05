# fractal-vis

Drei Fraktal-Visualisierungen, die auf Musik reagieren:

- **Mandelbrot-Deep-Zoom**: https://butzifutz.github.io/fractal-vis/
- **IFS: Barnsley-Farn & Romanesko**: https://butzifutz.github.io/fractal-vis/ifs/ (siehe unten)
- **Logistische Gleichung**: https://butzifutz.github.io/fractal-vis/logistic/ (siehe unten)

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

---

# IFS: Farn & Romanesko (`ifs/`)

Punktwolken per **Chaos Game**: Jeder neue Punkt fliegt sichtbar vom vorigen Punkt x zu seinem Bild f_i(x) – wahlweise gerade oder auf der **Spiralbahn** f_i^τ(x) um den Fixpunkt der Regel (gespiegelte Regeln wie f₄ fliegen gerade).

- **Aufbau: Staub** (Standard): leer beginnen, Punkte verblassen nach ~9 s; beim Hineinzoomen zeigt die nächste Kopie nur seit Beginn des Eintauchens geborene Punkte und wird von der Musik aufgefüllt. **Aufbau: voll**: die ganze Form bleibt stehen.

- **Formen**: Barnsley-Farn (4 Regeln), Sierpinski-Teppich (8 Regeln, Färbung „Adresse“ = letzte zwei Regeln, k mod 8 / k mod 64), Sierpinski-Tetraeder (3D, 4 Regeln, Dimension 2, Adresse k mod 4 / k mod 16), Romanesko 2D und 3D (je 2 Regeln: Drehung um den goldenen Winkel 137,5° + Mini-Knospe). Spiralpaar 5/8, 8/13 oder 13/21 über s; Knospengröße t = q/(1+q), q = √(0,64·(1−s²)).
- **Färbung**: Natur, Collage (zuletzt angewandte Regel), Spiralen k mod n (k = f_A-Schritte seit dem letzten f_B = Knospennummer); beim Farn „Fiederpaare k mod n“ (k = Nummer des Fiederpaars von unten). Bei „Auto“ wechselt n alle 16 Beats im Fibonacci-Paar; jeder Beat lässt die nächste Spirale aufleuchten.
- **Endloser Zoom ohne Präzisionsproblem**: Die Kamera fährt auf einer Spiralbahn (Potenz F^τ um den Fixpunkt) in eine Kopie F(A) hinein; ist sie bildfüllend, wird die Kamera zurückgesetzt und F auf einen Stapel gelegt. Gezeichnet werden drei Lagen derselben Punktwolke (vorige Ebene, aktuelle, nächste). Rein und raus beliebig weit. Ziele: Romanesko-Spiralmitte f_A^F (F = Fibonacci-Zahl, weil 13·137,5° nur −12,4° ergibt), Knospe k = f_A^k ∘ f_B; Farnspitze f₂⁵, Fiederblatt f₂^k ∘ f₃.
- **Musik**: Lautstärke → Punkte pro Sekunde; Lautstärke gegenüber dem längeren Mittel → Zoomrichtung (rein/raus); Beat → Punkteschwall, Spiral-Highlight, Ziel eher Knospe/Fiederblatt; Klangfarbe → Farbton/Drehung; Lautstärke kippt in 3D die Knospen (Kippwinkel α).
- **Bedienung**: Ziehen dreht (3D), Mausrad oder zwei Finger zoomen. Auto-Qualität regelt die Zahl der gezeichneten Punkte auf ~30 fps.

---

# Logistische Gleichung (`logistic/`)

x_{n+1} = r·x_n·(1 − x_n), gerechnet im Prozessor mit doppelter Genauigkeit und als Dichtebild dargestellt (logarithmische Helligkeit: Zyklen leuchten, Chaos bleibt Schleier).

- **Diagramm-Zoom**: Start bei r = 2…4. Der Zoom sucht automatisch Fenster (periodische Spalten, die links an Chaos grenzen; relative Periode ≥ 3) und fährt in deren mittleres Band um x = 0,5, eine verkleinerte, teils gespiegelte Kopie des ganzen Diagramms (3 → 9 → 27 → 81 …). Musik: Tempo; nach ~24 Beats an einer ruhigeren Stelle schnell zurück und in ein Fenster anderer Periode.
- **90°-Drehung** (optional, Standard ist die flache 2D-Ansicht): die verborgene Zeitachse n wird aufgeklappt; für einen Streifen um die Bildmitte sieht man die Bahn ab x₀ (Einschwingen → Fixpunkt, Zyklus oder Chaos). Ansicht „Auto“: alle 32 Beats für 8 Beats.
- **Straße**: das 2D-Diagramm ist nach vorn umgekippt und um 90° gedreht (r zeigt zum Horizont, x quer); vor dir die Bifurkationskurve, am Horizont das Chaos, Blick immer geradeaus. Fahrt in u = −ln(r∞ − r) (jede Verdopplung gleich lang, ln δ); die Ebene wird um das Auto in Fahrtrichtung mit 1/(r∞ − r) und quer um α pro Verdopplung gestreckt – der Chaos-Beginn bleibt immer gleich weit voraus. An jeder Gabelung entscheidet der Zufall über links oder rechts. Kaskaden: Hauptkaskade, Fenster Periode 3 und 5; Häufungspunkte r∞ vorab mit 50 Stellen berechnet (`tools/logistic/feig.py`).
