import streamlit as st
import folium
import pandas as pd
from streamlit_folium import st_folium
from data import locations, parcel_volume
from routing import optimize_route

st.set_page_config(page_title="QuickDeliver VRP", layout="wide")

st.title("🚚 QuickDeliver Logistics Routing System")

# Sidebar inputs
st.sidebar.header("Vehicle Settings")

capacity = st.sidebar.slider("Vehicle Capacity", 50, 200, 120)
hour = st.sidebar.slider("Pickup Hour", 6, 20, 10)

route, km, fuel = optimize_route(capacity, hour)

# Map
m = folium.Map(location=[-17.82, 31.05], zoom_start=7)

for name, coord in locations.items():
    folium.Marker(
        coord,
        tooltip=name,
        popup=f"{name} | Volume: {parcel_volume[name]}"
    ).add_to(m)

st.subheader("📍 Pickup Locations")
st_folium(m, width=900, height=500)

# Dashboard
st.subheader("📊 Route Optimisation Dashboard")

col1, col2, col3 = st.columns(3)

col1.metric("Route Distance (km)", km)
col2.metric("Fuel Cost ($)", fuel)
col3.metric("Stops", len(route))

st.write("### Optimized Route")
st.write(route)

# Capacity check
st.subheader("🚚 Capacity Usage")

df = pd.DataFrame({
    "Location": route,
    "Volume": [parcel_volume[r] for r in route]
})

st.bar_chart(df.set_index("Location"))