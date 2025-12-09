# 🗺 GPXheatmapper

Converti attività **GPX** (o ZIP contenenti GPX) in un **GeoJSON** e visualizzale su una **mappa interattiva** tramite Streamlit e Folium.  
Ideale per esportazioni da **Strava, Garmin, Suunto, Komoot, Wikiloc o qualsiasi dispositivo GPS**.
Utile per visualizzare statistiche personali, creare una mappa della propria attività outdoor e generare dataset unificati per analisi GIS.

## ✨ Funzionalità

- 🟦 Upload **GPX singoli o multipli**
- 🟩 Supporto **ZIP con GPX dentro a qualsiasi profondità**
- 🌍 Mappa interattiva Folium integrata in Streamlit
- 📥 Download **GeoJSON** + **GeoJSON gzip (.gz)** per ridurre dimensioni
- 🔌 Funziona offline, nessuna API esterna necessaria
- 🔓 Libero utilizzo (MIT License)

## 📦 Installazione

### 1. Clona la repository

```bash
git clone https://github.com/<username>/GPXheatmapper.git
cd GPXheatmapper
```

### 2. (Consigliato) Crea un ambiente virtuale

```bash
python -m venv venv
```

### 3. Attiva l'ambiente

Windows

```bash
venv\Scripts\activate
```

Mac/Linux

```bash
source venv/bin/activate
```

### 4. Installa le dipendenze

```bash
pip install -r requirements.txt
```

### 5. Avvia l'app

```bash
streamlit run app.py
```

Apri nel browser:
👉 http://localhost:8501/

## 🧠 Come si usa

Apri l'interfaccia Streamlit

Trascina file .gpx o .zip (anche multipli)

Le tracce verranno parsate e mostrate sulla mappa

Puoi scaricare:

tracks.geojson

tracks.geojson.gz (versione compressa)
