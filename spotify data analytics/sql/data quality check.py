import mysql.connector
class DataQualityCheck:
    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="project@123",
            database="spotify_analytics",
        )
        self.cursor = self.connection.cursor()

    def count(self):
        self.cursor.execute("SELECT COUNT(*) FROM fact_streams")
        print(self.cursor.fetchall())

        self.cursor.execute("SELECT COUNT(*) FROM dim_track")
        print(self.cursor.fetchall())

        self.cursor.execute("SELECT COUNT(*) FROM dim_track WHERE track_id IS NULL;")
        print(self.cursor.fetchall())

        self.cursor.execute(""" SELECT COUNT(*) FROM fact_streams f
                                LEFT JOIN dim_track t ON f.track_id = t.track_id
                                WHERE t.track_id IS NULL; """)
        print(self.cursor.fetchall())

        self.cursor.close()

qualty_check = DataQualityCheck()
qualty_check.count()