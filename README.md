# Kursumfrage – FinTech in der internationalen Zusammenarbeit (GIZ, Dez. 2026)

Statische Umfrageseite (GitHub Pages). Stimmen werden anonym an ntfy.sh gesendet (Topic in `index.html`),
Ergebnisse live per Server-Sent Events angezeigt. Eine GitHub Action sichert alle 30 Minuten alle Stimmen in `archive.json`,
da ntfy.sh Nachrichten nur ca. 12 Stunden vorhält.
