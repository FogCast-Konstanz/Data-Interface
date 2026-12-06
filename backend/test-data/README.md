# Lokaler Stationsdaten-Snapshot

- **Quelle:** `https://fogcast.in.htwg-konstanz.de/api/weatherstation`
- **Abdeckung:** 24.07.2025 17:51:18 UTC bis 18.11.2026 08:18:31 UTC.
- **Inhalt:** 577.550 echte Messpunkte; bereitgestellt als JSON-Export (ca. 74 MB), lokal als gzip-Datei (ca. 13 MB) gespeichert.
- **Felder:** Zeitstempel, Lufttemperatur (`temperature`), Luftfeuchtigkeit (`humidity`) und Wassertemperatur (`water_temperature`).
- **Letzte Messung im Export:** 18.11.2026 08:18:31 UTC. Der spätere Teil enthält keine Messungen.
- **Verwendung:** ausschließlich lokales Entwicklungssetup. Der Snapshot wird einmalig in eine lokale InfluxDB importiert; die normale Backend-API fragt ihn wie die Server-API über Flux ab.
- **Grenze:** Der Export enthält keine älteren Jahresdaten und keine Vorhersagewerte. Lokale Fallback-Abfragen liefern eine leere Liste; fehlende Messungen werden nicht künstlich ergänzt.

Der Export enthält jetzt die bereitgestellte längere Historie bis zurück in den Juli 2025. Er wird nicht in das Backend-Docker-Image aufgenommen und nicht auf einen Server deployed. Für Messungen nach dem 18.11.2026 ist ein neuerer Export oder ein freigegebener Datenbank-Lesezugang nötig.
