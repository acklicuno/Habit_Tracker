import requests
from datetime import datetime, timedelta

# --------- CREATE YOUR USER ----------------
PIXELA_ENDPOINT = 'https://pixe.la/v1/users'
TOKEN = "im_making_this_up"
USERNAME = "judge"
GRAPH_ID = "graph1"

USER_PARAMS = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"

}

# response = requests.post(url=PIXELA_ENDPOINT, json=USER_PARAMS)
# print(response.text)
# --------- CREATE GRAPH -----------------
GRAPH_ENDPOINT = f"{PIXELA_ENDPOINT}/{USERNAME}/graphs"

GRAPH_PARAMS = {
    "id": GRAPH_ID,
    "name": "Cycling Graph",
    "unit": "Km",
    "type": "float",
    "color": "sora"
}

HEADERS = {
    "X-USER-TOKEN": TOKEN,
}

# response = requests.post(url=GRAPH_ENDPOINTS, json=GRAPH_PARAMS, headers=HEADERS)
# print(response.text)

# --------- POST YOUR DATA TO GRAPH -----------
today = datetime.now()
# today = datetime(year=2026, month 6, day 21

PIXEL_ENDPOINT = f"{GRAPH_ENDPOINT}/{GRAPH_ID}"

PIXEL_PARAMS = {
    "date": today.strftime("%Y%m%d"), # Formatting time from the datetime module correctly for the parameters
    "quantity":input("How many kilometers did your run today?:"),
}

response = requests.post(url=PIXEL_ENDPOINT, json=PIXEL_PARAMS, headers=HEADERS)
print(response.text)

# --------- EDIT YOUR DATA ON GRAPH -------
YESTERDAY = datetime.today() - timedelta(days=1)
date_str = YESTERDAY.strftime("%Y%m%d")
PIXEL_EDITING_ENDPOINT = f"{PIXEL_ENDPOINT}/{date_str}/"

PIXEL_EDITING_PARAMS = {
    "quantity": "3"
}
# Updating
# response = requests.put(url=PIXEL_EDITING_ENDPOINT,json=PIXEL_EDITING_PARAMS, headers=HEADERS)
# print(response.text)

# Deleting
# response = requests.delete(url=PIXEL_EDITING_ENDPOINT,json=PIXEL_EDITING_PARAMS, headers=HEADERS)
# print(response.text)



