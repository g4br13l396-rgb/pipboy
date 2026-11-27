# Pip-Boy - Watch Face (Wear OS 5, Watch Face Format v2)
Watchface personale per Xiaomi Watch 2 Pro in stile terminale retrò a fosfori verdi (uso personale).

Dati in tempo reale:
- ora (hh:mm) con i secondi a fianco, giorno della settimana, data e anno
- batteria a 8 segmenti più la percentuale
- passi con barra (piena a 10.000)
- battito cardiaco con linea ECG (due trattini finché non c'è una misura)
- distanza percorsa **stimata dai passi** (0,75 m per passo): Watch Face Format non fornisce la distanza
- schede in alto (Stato · Salute · Dati) solo decorative
- linee di scansione da monitor CRT e cursore "_" che lampeggia ogni secondo
- **colore dei fosfori personalizzabile dall'orologio** (tieni premuto il quadrante → Personalizza): Verde (predefinito), Ambra, Ciano, Blu, Rosso, Bianco
- modalità always-on semplificata (ora e data, luminosità ridotta)

La grafica fissa è disegnata in bianco (luminosità nell'alpha) e colorata sull'orologio con `tintColor`.
Grafica rigenerabile con `python3 tools/gen.py app/src/main/res/drawable app/src/main/res/font`
Font: DejaVu Sans Mono (licenza libera Bitstream Vera / DejaVu).

La chiave di firma è fissa (`app/debug.keystore`): gli aggiornamenti si installano con `adb install -r`.
L'APK compilato da GitHub Actions viene pubblicato sul ramo `apk` (`pipboy.apk`).
