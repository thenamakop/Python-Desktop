import mapbox

mapbox_client = mapbox.Client(
    access_token="REMOVED_SECRET"
)

response = mapbox_client.directions(
    [[start_longitude, start_latitude], [end_longitude, end_latitude]],
    profile="driving",
    steps=True,
)
