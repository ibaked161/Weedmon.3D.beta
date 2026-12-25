# Weedmon – 3D-Grafikbeta

**Spielen:** https://ibaked161.github.io/Weedmon.3D.beta/

Begehbare Grafikvorschau von Sonnenruh und dem Weg zur Silberflussbrücke. Sie läuft unabhängig vom Hauptspiel ([monster-world](https://github.com/ibaked161/monster-world)) und liest oder schreibt keine Spielstände. Kämpfe, Händler und Fortschritt gibt es hier nicht.

## Bedienung

Auf einen Weg tippen oder „Zur Brücke“ wählen. Tag/Nacht, Zoom und Grafikmodus (Sparsam, Auto, Fein) lassen sich umschalten. Unter den Grafikoptionen steht die Bildrate des Geräts.

## Technik

Die 3D-Modelle und die Beleuchtung wurden in Blender vorberechnet. Die Darstellung kombiniert gerenderte Hintergründe, eine Höhenkarte, Animationsbilder und bewegte Effekte. Die Wegsuche stammt aus der Spielversion 91d62e4.

- Im Hauptordner liegt die fertige, spielbare Vorschau (`index.html`, `world.js`, `preview.js` und die Grafiken).
- `quelle/` enthält die Modell-, Szenen- und Hilfsdateien.
- `node quelle/check.cjs` prüft Wege, Grafikdateien und dass kein Spielstand angefasst wird.

Lokal starten: `python3 -m http.server 8080` und http://localhost:8080/ öffnen.
