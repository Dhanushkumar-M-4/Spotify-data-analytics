import mysql.connector
import pandas as pd

conn = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="project@123",
    database="Spotify_analytics"
)
cursor = conn.cursor()
query="""SELECT
    t.track_name,
    a.artist_name,
    al.album_name,
    year(al.release_date) as year,
    month(al.release_date) as month,
    f.popularity,
    t.duration_ms,
    t.explicit
FROM fact_streams f
JOIN dim_track t ON f.track_id = t.track_id
JOIN dim_artist a ON f.artist_id = a.artist_id
JOIN dim_album al ON f.album_id = al.album_id
JOIN dim_date d ON f.date_id = d.date_id;
"""
data=pd.read_sql(query, conn)
data.to_csv("songs.csv", index=False)

'''cursor.execute("truncate table dim_track;")
cursor.execute("truncate table dim_album;")
cursor.execute("truncate table dim_artist;")
cursor.execute("truncate table dim_date;")
cursor.execute("truncate table fact_streams;")

'''