import streamlit as st
import gpxpy
import zipfile
import folium
import geopandas as gpd
from shapely.geometry import LineString
import tempfile
import gzip
import shutil
import os

st.set_page_config(page_title="GPXheatmapper", layout="wide")

st.title("🗺 GPXheatmapper — Upload & Visualizza Tracce")
st.write("Carica file **GPX** o uno **ZIP** contenente GPX, genera la mappa e scarica il GeoJSON (anche compresso).")

uploaded_files = st.file_uploader(
    "Trascina qui GPX / ZIP",
    type=["gpx", "zip"],
    accept_multiple_files=True,
)

MAP_RADIUS = st.slider("Zoom iniziale", 5, 15, 10)
center_lat = st.number_input("Latitudine centro mappa", value=45.6983)
center_lon = st.number_input("Longitudine centro mappa", value=9.6773)

if uploaded_files:
    gpx_paths = []

    # === Salvataggio files ===
    with tempfile.TemporaryDirectory() as tmpdir:
        for file in uploaded_files:
            file_path = os.path.join(tmpdir, file.name)
            with open(file_path, "wb") as f:
                f.write(file.read())

            # Se ZIP -> estrazione e ricerca GPX
            if file_path.endswith(".zip"):
                with zipfile.ZipFile(file_path, "r") as zip_ref:
                    zip_ref.extractall(tmpdir)

                for root, _, files in os.walk(tmpdir):
                    for f in files:
                        if f.lower().endswith(".gpx"):
                            gpx_paths.append(os.path.join(root, f))
            else:
                gpx_paths.append(file_path)

        # === Parsing GPX ===
        geoms = []
        for gpx_file in gpx_paths:
            with open(gpx_file, "r", encoding="utf-8") as f:
                gpx = gpxpy.parse(f)
                for track in gpx.tracks:
                    for segment in track.segments:
                        pts = [(p.longitude, p.latitude) for p in segment.points]
                        if len(pts) > 1:
                            geoms.append(LineString(pts))

        if not geoms:
            st.error("Nessuna traccia valida nei file caricati.")
            st.stop()

        # === GeoJSON ===
        gdf = gpd.GeoDataFrame(geometry=geoms, crs="EPSG:4326")
        geojson_bytes = gdf.to_json().encode("utf-8")

        # compress in memory
        gz_bytes = gzip.compress(geojson_bytes)

        st.subheader("📦 Download")
        col1, col2 = st.columns(2)

        with col1:
            st.download_button(
                "📥 Scarica GeoJSON",
                geojson_bytes,
                "tracks.geojson",
                "application/geo+json"
            )

        with col2:
            st.download_button(
                "📥 Scarica GeoJSON compresso (.gz)",
                gz_bytes,
                "tracks.geojson.gz",
                "application/gzip"
            )

        # === Mappa interattiva ===
        m = folium.Map(location=[center_lat, center_lon], zoom_start=MAP_RADIUS, tiles="CartoDB Positron")

        for geom in geoms:
            folium.PolyLine([(lat, lon) for lon, lat in geom.coords], color="blue", weight=2).add_to(m)

        from streamlit.components.v1 import html
        html(m._repr_html_(), height=650)

        st.success("🌍 Mappa generata — puoi scaricare GeoJSON e GeoJSON.gz")
