import requests

# Mock API Exercise: Music Album
# This is my own mockapi.io endpoint for the Album resource.
API_ENDPOINT = "https://6b09ac8f6a4ecd58b007d1e5.mockapi.io/Album"


# ---------------------------------------------------------------
# GET - read all songs
# ---------------------------------------------------------------
print("=== GET ===")
try:
    response = requests.get(API_ENDPOINT)
    response.raise_for_status()
    print("Status code:", response.status_code)
    songs = response.json()
    for song in songs:
        print(song)
except requests.exceptions.RequestException as e:
    print("GET error:", e)


# ---------------------------------------------------------------
# TODO POST - create a new song on the API
# ---------------------------------------------------------------
print("\n=== POST ===")
new_song = {"name": "Human Nature", "rate": "7"}
try:
    response = requests.post(API_ENDPOINT, json=new_song)
    response.raise_for_status()
    print("Status code:", response.status_code)  # expected: 201
    print("New song:", response.json())
except requests.exceptions.RequestException as e:
    print("POST error:", e)


# ---------------------------------------------------------------
# TODO PUT - replace an existing song's data
# ---------------------------------------------------------------
print("\n=== PUT ===")
song_id = "1"
updated_song = {"name": "Thriller (Remastered)", "rate": "10"}
try:
    response = requests.put(API_ENDPOINT + "/" + song_id, json=updated_song)
    response.raise_for_status()
    print("Status code:", response.status_code)  # expected: 200
    print("Updated song:", response.json())
except requests.exceptions.RequestException as e:
    print("PUT error:", e)


# ---------------------------------------------------------------
# TODO DELETE - remove a song from the API
# ---------------------------------------------------------------
print("\n=== DELETE ===")
delete_id = "3"
try:
    response = requests.delete(API_ENDPOINT + "/" + delete_id)
    response.raise_for_status()
    print("Status code:", response.status_code)  # expected: 200
    print("Deleted song:", response.json())
except requests.exceptions.RequestException as e:
    print("DELETE error:", e)

# Follow-up GET on the deleted id: this should fail with an HTTP error (404)
print("\n=== Follow-up GET on deleted id ===")
try:
    response = requests.get(API_ENDPOINT + "/" + delete_id)
    response.raise_for_status()
    print(response.json())
except requests.exceptions.RequestException as e:
    print("Expected error after delete:", e)
