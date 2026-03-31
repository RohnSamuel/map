import folium

# Chennai coordinates
chennai_coords = [13.0827, 80.2707]

# Create map
m = folium.Map(
    location=chennai_coords,
    zoom_start=12,
    control_scale=True
)

# City View
folium.TileLayer('OpenStreetMap', name='City View').add_to(m)

# Satellite View (this works fine)
folium.TileLayer(
    tiles='Esri.WorldImagery',
    name='Satellite View',
    attr='Tiles © Esri'
).add_to(m)

# Layer switcher
folium.LayerControl().add_to(m)

# Save
m.save("chennai_map.html")

print("Working! Open chennai_map.html")
