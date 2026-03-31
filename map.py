import folium
import webview
import os

# Chennai coordinates
chennai_coords = [13.0827, 80.2707]

# Create map centered on Chennai
m = folium.Map(
    location=chennai_coords,
    zoom_start=12,
    control_scale=True
)

# City View (default)
folium.TileLayer('OpenStreetMap', name='City View').add_to(m)

# Satellite View
folium.TileLayer(
    tiles='Esri.WorldImagery',
    name='Satellite View',
    attr='Tiles © Esri'
).add_to(m)

# Add toggle button
folium.LayerControl().add_to(m)

# Save map file
map_file = "chennai_map.html"
m.save(map_file)

# Create desktop window (NO browser)
webview.create_window(
    title="Chennai Map App",
    url=os.path.abspath(map_file),
    width=1000,
    height=700
)

webview.start()
