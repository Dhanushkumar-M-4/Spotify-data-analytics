'''import mysql.connector
import sys
class Connection():
    def __init__(self):
        super().__init__()

        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="project@123",
            database="Spotify_analytics"
        )
        self.cursor = self.connection.cursor()

    def analysis(self,query):
        self.cursor.execute(query)
        results = self.cursor.fetchall()
        for result in results:
            print(result)


    def drop_table(self):
        self.cursor.execute("TRUNCATE TABLE tracks_details;")
        self.cursor.close()
        self.connection.close()

connection = Connection()

query="""SELECT
    a.artist_name,
    ROUND(AVG(f.popularity), 2) AS avg_popularity
FROM fact_streams f
JOIN dim_artist a ON f.artist_id = a.artist_id
GROUP BY a.artist_name
ORDER BY avg_popularity DESC;
"""
connection.analysis(query)
'''
import mysql.connector
import config.config as config

class Connection:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host=config.MYSQL_HOST,
            user=config.MYSQL_USER,
            passwd=config.MYSQL_PASSWORD,
            database=config.MYSQL_DATABASE
        )
        self.cursor = self.connection.cursor()