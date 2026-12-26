# Weedmon – 3D-Beta in Sonnenruh

[Jetzt spielen](https://ibaked161.github.io/Weedmon.3D.beta/)

Die ersten beiden Aufgaben aus [Weedmon](https://github.com/ibaked161/monster-world) sind in der bisherigen 3D-Ansicht spielbar. Das Gebiet reicht von Sonnenruh bis zur Silberflussbrücke. Weitere Regionen, Innenräume, Entwicklungen und Onlinefunktionen sind noch nicht umgesetzt.

## Dein erster Ausflug

1. Du startest mit Laubfenn auf Level 3, 10 Fangsteinen, 2 Heiltränken und 30 Talern. Tippe auf Ruben mit dem Ausrufezeichen. Die Aufgabe „Erste Kämpfe“ läuft von Beginn an.
2. Tippe direkt auf ein wildes Mon und wähle den Kampf. Blubbi ist ein guter erster Gegner, weil Blatthieb gegen Wasser besonders stark ist. Jeder Zug zeigt dir die aktuelle Fangchance. Ein Fang zählt für deine Sammlung, ein Sieg für Rubens erste Aufgabe.
3. Heilerin Lina neben dem roten Haus heilt alle kostenlos. Bei Mira am blauen Haus kaufst du Fangsteine, Supersteine und Heiltränke. Tippe auf die Figuren, um mit ihnen zu sprechen.
4. Hole nach drei Siegen deine Belohnung bei Ruben ab. Für „Sammelfieber“ zählen vier verschiedene Arten einschließlich Laubfenn.
5. Unter **Team** kannst du deinen Namen eintragen, deinen Fortschritt ansehen und den ersten Kämpfer wechseln. Ab dem siebten Mon landen Fänge in der Reserve. Auf der Karte folgt dir weiterhin Laubfenn.

Tippe auf einen Weg zum Laufen oder nutze „Zur Brücke“. Tag, Nacht, Zoom und Grafikmodus bleiben umschaltbar. Unter „Mons“ kannst du alle sieben Porträts durchblättern. Besiegte und gefangene Mons tauchen nach 45 Sekunden wieder auf.

## Spielstand

Die Beta nutzt im aktuellen Browser ausschließlich den lokalen Schlüssel `weedmon.3d.beta.sonnenruh.v1`. Das Hauptspiel bleibt unabhängig. Die Beta speichert unter anderem die Position, das Team und laufende Kämpfe. Bei einer Warnung kann der aktuelle Fortschritt nur für diese Sitzung verfügbar sein. Beim Löschen der Websitedaten geht der lokale Stand verloren.

## Technik

Die 3D-Modelle und die Beleuchtung wurden in Blender vorberechnet. Die Darstellung kombiniert gerenderte Hintergründe, eine Höhenkarte, Animationsbilder und bewegte Effekte. Die Wegsuche stammt aus der Spielversion 91d62e4.

- `world.js` und `preview.js` übernehmen Karte, Steuerung und Darstellung. Die Figuren bleiben in `actors.webp` mit der Schattenebene `shade.webp`. Spielstände enthalten keine Grafikdaten.
- `adventure.js` enthält die ausgewählten Regeln, Artenwerte und den Spielstand. `play.js` verbindet die Oberfläche mit der Szene, `play.css` gestaltet die Dialoge.
- `quelle/` enthält die Modell-, Szenen- und Hilfsdateien.
- `node quelle/check.cjs` prüft Wege, Grafikdateien und die Trennung von Darstellung und Speicherung.
- `node quelle/adventure.test.cjs` prüft Kampf, Fangen, Erfahrung, Aufgaben, Handel und Speicherfehler.
- `node quelle/mobile.test.cjs` testet die Touch-Bedienung mit Playwright und Chromium. Optional gibt `CHROMIUM` den Pfad zum Browser an.
- Optional prüft `node quelle/preview.test.cjs` mit `@napi-rs/canvas` die Zeichenfunktionen im Hochformat, das Antippen, alle sieben Porträts und die Tour zur Brücke und zurück.
- Die sechs zusätzlichen Mons stammen aus `quelle/mons.py`. Der Aufruf `blender -b -P mons.py` aus dem Ordner `quelle` erzeugt `/tmp/mons.png` mit acht Posen pro Reihe. Für die Webfassung im selben Ordner `magick /tmp/mons.png -blur 0x.47 -modulate 101,116,100 -quality 93 ../mons.webp` ausführen.

Lokal starten: `python3 -m http.server 8080` und http://localhost:8080/ öffnen.
