from data_analysis import Connection
import pandas as pd
class ETLHealth(Connection):
    def __init__(self):
        super().__init__()

    def etl_health(self,query):

        return pd.read_sql(query,self.connection)

query="""
  SELECT 
    COUNT(DISTINCT track_id) AS total_tracks,
    COUNT(DISTINCT artist_id) AS total_artists,
    COUNT(DISTINCT album_id) AS total_albums
FROM fact_streams;

"""
top_popular_tracks = ETLHealth()
data=top_popular_tracks.etl_health(query)

print(data)