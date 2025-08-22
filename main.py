import requests
from datetime import datetime
from bs4 import BeautifulSoup
from authorization import Authorization

header = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/135.0.0.0 Safari/537.36"
}

user = input("Which year do you want to travel to? Type the date in this format YYYY-MM-DD\n")
# strptime() (string parse time): Converts a string to a datetime object
# strftime() (string format time): Converts a datetime object to a formatted string
date = datetime.strptime(user, "%Y-%m-%d")
formatted_date = datetime.strftime(date, "%Y-%m-%d")

url = "https://www.billboard.com/charts/hot-100/" + formatted_date
connection = requests.get(url=url, headers=header)
song_page = connection.text

soup = BeautifulSoup(song_page, "html.parser")
soup_span = soup.select(selector="li ul li h3")

top_100_song_list = [song.getText().strip() for song in soup_span]
# print(top_100_song_list)

auth = Authorization()
client_user = auth.user_authentication()

song_urls = []
for song in top_100_song_list:
    try:
        result = client_user.search(q=f"track: {song} year: {formatted_date}", type="track")
        # If the result exist then the songs were found and we extract there url
        if result['tracks']['items']:
            uri = result['tracks']['items'][0]['uri']
            song_urls.append(uri)
            print(song_urls)
    except Exception as e:
        print(f"{e} Song not found.")

# Creating new playlist on Spotify
playlist_name = f"Billboard Hot 100 - {formatted_date}"
description = "Top 100 songs on Billboard based on year."

user_id = client_user.current_user()["id"]

playlist = client_user.user_playlist_create(
    user=user_id,
    name=playlist_name,
    public=False,
    description=description
)
# Adding songs to the playlist
client_user.playlist_add_items(playlist_id=playlist["id"], items=song_urls)
















































