from data_analysis import Connection

class AlbumPerformance(Connection):
    def __init__(self):
        super().__init__()

    def album_performance(self,query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

query="""
        SELECT 
    al.album_name,
    ROUND(AVG(f.popularity), 2) AS avg_popularity
FROM fact_streams f
JOIN dim_album al ON f.album_id = al.album_id
GROUP BY al.album_name
ORDER BY avg_popularity DESC;


"""
top_popular_tracks = AlbumPerformance()
for i in top_popular_tracks.album_performance(query):
    print(i)