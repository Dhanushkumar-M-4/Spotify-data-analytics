from scripts.extract_data import Extract
from datetime import date
class Transform(Extract):
    def __init__(self):
        super().__init__()

    def transform(self, queries=None, limit=1):

        tracks = self.search_tracks(queries, limit)
        artist_list, album_list, track_list, date_list, fact_list = [], [], [], [], []
        today = date.today()

        for track in tracks:
            if "popularity" not in track or not track.get("artists"):
                continue

            artist_list.append((
                track["artists"][0]["id"],
                track["artists"][0]["name"],
                None,
                track["popularity"]
            ))

            album_list.append((
                track["album"]["id"],
                track["album"]["name"],
                track["album"]["release_date"],
                track["album"]["total_tracks"]
            ))

            track_list.append((
                track["id"],
                track["name"],
                track["album"]["id"],
                track["artists"][0]["id"],
                track["duration_ms"]/60000,
                track["explicit"]
            ))

            date_list.append((
                today,
                today.year,
                today.month,
                today.day,
                today.strftime("%A")
            ))

            fact_list.append((
                track["id"],
                track["artists"][0]["id"],
                track["album"]["id"],
                today,
                track["popularity"]
            ))

        return artist_list, album_list, track_list, date_list, fact_list
