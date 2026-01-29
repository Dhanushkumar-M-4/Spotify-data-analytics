from data_analysis import Connection

class TopPopularTracks(Connection):
    def __init__(self):
        super().__init__()

    def top_tracks(self,query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

query="""
        SELECT 
    t.track_name,
    a.artist_name,
    f.popularity
FROM fact_streams f
JOIN dim_track t ON f.track_id = t.track_id
JOIN dim_artist a ON f.artist_id = a.artist_id
ORDER BY f.popularity DESC
LIMIT 10;

"""
top_popular_tracks = TopPopularTracks()
for i in top_popular_tracks.top_tracks(query):
    print(i)