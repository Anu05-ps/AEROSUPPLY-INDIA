from pathlib import Path

path = Path("app.py")
app = path.read_text(encoding="utf-8-sig")

marker = '    st.subheader("Organisation distribution by state")'

map_code = '''
    st.subheader("India | MRO Geographic Network")
    st.caption(
        "Marker size represents the number of recorded organisations. "
        "Locations are approximate state-centre coordinates, not facility addresses."
    )

    state_coordinates = {
        "Andhra Pradesh": (15.9129, 79.7400),
        "Arunachal Pradesh": (28.2180, 94.7278),
        "Assam": (26.2006, 92.9376),
        "Bihar": (25.0961, 85.3131),
        "Chhattisgarh": (21.2787, 81.8661),
        "Goa": (15.2993, 74.1240),
        "Gujarat": (22.2587, 71.1924),
        "Haryana": (29.0588, 76.0856),
        "Himachal Pradesh": (31.1048, 77.1734),
        "Jharkhand": (23.6102, 85.2799),
        "Karnataka": (15.3173, 75.7139),
        "Kerala": (10.8505, 76.2711),
        "Madhya Pradesh": (22.9734, 78.6569),
        "Maharashtra": (19.7515, 75.7139),
        "Manipur": (24.6637, 93.9063),
        "Meghalaya": (25.4670, 91.3662),
        "Mizoram": (23.1645, 92.9376),
        "Nagaland": (26.1584, 94.5624),
        "Odisha": (20.9517, 85.0985),
        "Punjab": (31.1471, 75.3412),
        "Rajasthan": (27.0238, 74.2179),
        "Sikkim": (27.5330, 88.5122),
        "Tamil Nadu": (11.1271, 78.6569),
        "Telangana": (18.1124, 79.0193),
        "Tripura": (23.9408, 91.9882),
        "Uttar Pradesh": (26.8467, 80.9462),
        "Uttarakhand": (30.0668, 79.0193),
        "West Bengal": (22.9868, 87.8550),
        "Delhi": (28.6139, 77.2090),
        "Jammu and Kashmir": (33.7782, 76.5762),
        "Ladakh": (34.1526, 77.5771),
        "Puducherry": (11.9416, 79.8083),
        "Chandigarh": (30.7333, 76.7794),
    }

    map_data = (
        filtered.groupby("state", as_index=False)
        .size()
        .rename(columns={"size": "organisation_count"})
    )
    map_data["latitude"] = map_data["state"].map(
        lambda x: state_coordinates.get(x, (None, None))[0]
    )
    map_data["longitude"] = map_data["state"].map(
        lambda x: state_coordinates.get(x, (None, None))[1]
    )
    map_data = map_data.dropna(subset=["latitude", "longitude"])

    if not map_data.empty:
        fig_map = px.scatter_geo(
            map_data,
            lat="latitude",
            lon="longitude",
            size="organisation_count",
            color="organisation_count",
            hover_name="state",
            hover_data={"organisation_count": True, "latitude": False, "longitude": False},
            size_max= thirty if False else 30,
            color_continuous_scale=["#F6C89F", "#E87532", "#14283F"],
            projection="mercator",
            title="Recorded MRO organisations by state"
        )
        fig_map.update_geos(
            scope="asia",
            center={"lat": 22.5, "lon": 82.0},
            projection_scale=4.2,
            showcountries=True,
            countrycolor="#AAB7C4",
            showland=True,
            landcolor="#EEF1F4",
            showocean=True,
            oceancolor="#F7F9FB",
            showcoastlines=True,
            coastlinecolor="#AAB7C4",
            lataxis_range=[5, 38],
            lonaxis_range=[67, 98]
        )
        fig_map.update_layout(
            height=570,
            margin={"l": 0, "r": 0, "t": 55, "b": 0},
            paper_bgcolor="#F4F6F8",
            plot_bgcolor="#F4F6F8",
            coloraxis_colorbar_title="Organisations"
        )
        st.plotly_chart(fig_map, use_container_width=True)
    else:
        st.info("No mapped state locations are available for the selected filters.")

    st.caption(
        "State-centre markers are geographic approximations. They must not be "
        "interpreted as the actual locations of individual MRO facilities."
    )

'''

if marker not in app:
    raise RuntimeError("Could not find the MRO geographic section. No changes made.")

if "India | MRO Geographic Network" not in app:
    app = app.replace(marker, map_code + marker, 1)

compile(app, str(path), "exec")
path.write_text(app, encoding="utf-8")
print("Interactive India MRO map added. Python syntax check passed.")
