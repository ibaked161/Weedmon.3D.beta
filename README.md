# Weedmon – 3D-Grafikbeta

**Spielen:** https://ibaked161.github.io/Weedmon.3D.beta/

Begehbare Grafikvorschau von Sonnenruh und dem Weg zur Silberflussbrücke. Sie läuft unabhängig vom Hauptspiel ([monster-world](https://github.com/ibaked161/monster-world)) und liest oder schreibt keine Spielstände. Kämpfe, Händler und Fortschritt gibt es hier nicht.

## Bedienung

Auf einen Weg tippen oder „Zur Brücke“ wählen. Tag/Nacht, Zoom und Grafikmodus (Sparsam, Auto, Fein) lassen sich umschalten. Unter den Grafikoptionen steht die Bildrate des Geräts.

Tippe auf ein Mon oder auf „Mons“ oben rechts. In der Nahansicht kannst du über das Bild wischen oder mit den Pfeilen durch alle sieben Mons blättern. Mit „×“ kehrst du an dieselbe Stelle zurück.

Am Sonnenplatz findest du Glutdrak, Blubbi, Honigwirr, Pilzknirps und Minzhopp. Mooskrabb wartet auf dem Weg zur Silberflussbrücke. Laubfenn begleitet dich weiterhin. Die Mons dienen dem Größen- und Animationsvergleich und lassen sich in der Vorschau nicht fangen.

## Technik

Die 3D-Modelle und die Beleuchtung wurden in Blender vorberechnet. Die Darstellung kombiniert gerenderte Hintergründe, eine Höhenkarte, Animationsbilder und bewegte Effekte. Die Wegsuche stammt aus der Spielversion 91d62e4.

- Im Hauptordner liegt die fertige, spielbare Vorschau (`index.html`, `world.js`, `preview.js` und die Grafiken).
- `quelle/` enthält die Modell-, Szenen- und Hilfsdateien.
- `node quelle/check.cjs` prüft Wege, Grafikdateien und dass kein Spielstand angefasst wird.
- Optional prüft `node quelle/preview.test.cjs` mit `@napi-rs/canvas` die Zeichenfunktionen im Hochformat, das Antippen, alle sieben Porträts und die Tour zur Brücke und zurück.
- Die sechs zusätzlichen Mons stammen aus `quelle/mons.py`. Der Aufruf `blender -b -P mons.py` aus dem Ordner `quelle` erzeugt `/tmp/mons.png` mit acht Posen pro Reihe. Für die Webfassung im selben Ordner `magick /tmp/mons.png -blur 0x.47 -modulate 101,116,100 -quality 93 ../mons.webp` ausführen.

Lokal starten: `python3 -m http.server 8080` und http://localhost:8080/ öffnen.
