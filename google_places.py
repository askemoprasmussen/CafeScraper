import os 
import requests
from dotenv import load_dotenv


print("Config loaded OK")
def search_nearby():
    load_dotenv()

    API_KEY = os.getenv("GOOGLE_API_KEY")
    if not API_KEY:
        raise SystemExit("Missing GOOGLE_API_KEY in .env")
    VIKTOR = (51.492922,-0.187122)
    # CHELSEA_CENTER = (51.4875, -0.1687)
    # RADIUS_M = 2000
    URL = "https://places.googleapis.com/v1/places:searchNearby"

    Body_dict = {
        "includedTypes" : ["cafe"],
        "maxResultCount": 20,
        "locationRestriction" : {
            "circle" : {
                "center" : {
                    "latitude" : VIKTOR[0],
                    "longitude" : VIKTOR[1]},
                "radius" : 1600
            }
        }
    }

    headers_dict = {
        "Content-Type" : "application/json",
        "X-Goog-Api-Key" : API_KEY, 
        "X-Goog-FieldMask" : "places.id,places.displayName,places.shortFormattedAddress,places.websiteUri",
    }
    json_response = requests.post(URL, json=Body_dict, headers=headers_dict)
    if json_response.status_code == 200:
        json_response = json_response.json()['places']
        # for rep in json_response:
        #     print(rep)
        # print(json_response.json())
    else:
        print(f"Error: {json_response.status_code}")
        print(json_response.text )

    return json_response

# search_nearby()