from data_analysis import Connection

class PopularityTrend(Connection):
    def __init__(self):
        super().__init__()

    def popularity_trend(self,query):
        self.cursor.execute(query)
        return self.cursor.fetchall()

query="""
        SELECT 
    d.date_id,
    ROUND(AVG(f.popularity), 2) AS avg_popularity
FROM fact_streams f
JOIN dim_date d ON f.date_id = d.date_id
GROUP BY d.date_id
ORDER BY d.date_id;

"""
top_popular_tracks = PopularityTrend()
for i in top_popular_tracks.popularity_trend(   query):
    print(i)