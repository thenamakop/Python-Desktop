import os
import mapbox

mapbox_client = mapbox.Client(
    access_token=os.environ['MAPBOX_ACCESS_TOKEN']
)

response = mapbox_client.directions(
    [[start_longitude, start_latitude], [end_longitude, end_latitude]],
    profile="driving",
    steps=True,
)
