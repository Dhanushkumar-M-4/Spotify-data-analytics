import spotipy
from spotipy.oauth2 import SpotifyClientCredentials
from config.config import SPOTIFY_CLIENT_ID, SPOTIFY_CLIENT_SECRET

class Extract:
    def __init__(self):
        self.sp = spotipy.Spotify(
            auth_manager=SpotifyClientCredentials(
                client_id=SPOTIFY_CLIENT_ID,
                client_secret=SPOTIFY_CLIENT_SECRET
            )
        )

    def search_tracks(self, queries, limit=1):

        results = []
        for query in queries:
            try:

                data = self.sp.search(q=query, type="track", limit=limit)
                results.extend(data["tracks"]["items"])

            except Exception as e:
                print(f"Error fetching {query}: {e}")

        return results
