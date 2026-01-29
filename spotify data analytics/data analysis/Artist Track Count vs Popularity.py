from data_analysis import Connection

class ArtistCount(Connection):
    def __init__(self):
        super().__init__()

    def artist_count(self,query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

query="""
       SELECT 
    a.artist_name,
    COUNT(t.track_id) AS track_count,
    ROUND(AVG(f.popularity), 2) AS avg_popularity
FROM dim_artist a
JOIN dim_track t ON a.artist_id = t.artist_id
JOIN fact_streams f ON t.track_id = f.track_id
GROUP BY a.artist_name
ORDER BY track_count DESC;

"""
top_popular_tracks = ArtistCount()
for i in top_popular_tracks.artist_count(   query):
    print(i)