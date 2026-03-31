import folium
import webview
import os

# Chennai coordinates
chennai_coords = [13.0827, 80.2707]

# Create map
m = folium.Map(location=chennai_coords, zoom_start=12)

folium.TileLayer('OpenStreetMap', name='City View').add_to(m)

folium.TileLayer(
    tiles='Esri.WorldImagery',
    name='Satellite View',
    attr='Tiles © Esri'
).add_to(m)

folium.LayerControl().add_to(m)

# Save file
map_file = "chennai_map.html"
m.save(map_file)

# Create window
window = webview.create_window(
    "Chennai Map App",
    os.path.abspath(map_file),
    width=1000,
    height=700
)

# ✅ Correct close event
def on_closed():
    if os.path.exists(map_file):
        os.remove(map_file)
        print("File deleted after closing")

# Attach event properly
window.events.closed += on_closed

# Start app
webview.start()
