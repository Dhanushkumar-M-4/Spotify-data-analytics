from data_analysis import Connection

class TopArtists(Connection):
    def __init__(self):
        super().__init__()

    def top_artists(self,query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

query="""
        SELECT 
    a.artist_name,
    ROUND(AVG(f.popularity), 2) AS avg_popularity
FROM fact_streams f
JOIN dim_artist a ON f.artist_id = a.artist_id
GROUP BY a.artist_name
ORDER BY avg_popularity DESC;


"""
top_popular_tracks = TopArtists()
for i in top_popular_tracks.top_artists(query):
    print(i)