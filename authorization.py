import spotipy
import os
from dotenv import load_dotenv
from spotipy.oauth2 import SpotifyOAuth

# Load environment variables from env file
load_dotenv()

class Authorization:
    def __init__(self):
        self.scope = "playlist-modify-private"
        self.client_id = os.getenv("CLIENT_ID")
        self.client_key = os.getenv("CLIENT_SECRET")
        self.redirected_url = "https://example.com"

    def user_authentication(self):
        # creating authorization manager
        sp = spotipy.Spotify(
            auth_manager=SpotifyOAuth(
            client_id=self.client_id,
            client_secret=self.client_key,
            redirect_uri=self.redirected_url,
            scope=self.scope,
            cache_path= ".cache"
        )
    )

        # Creating client object from authorization manager
        client = sp.current_user()
        # print(client)
        return sp