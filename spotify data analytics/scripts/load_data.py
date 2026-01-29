from scripts.transform import Transform
import mysql.connector
from config import config
class Load(Transform):
    def __init__(self):
        super().__init__()
        self.connection = mysql.connector.connect(
            host=config.MYSQL_HOST,
            user=config.MYSQL_USER,
            passwd=config.MYSQL_PASSWORD,
            database=config.MYSQL_DATABASE
        )
        self.cursor = self.connection.cursor()

    def insert_tracks(self,artist,album,track,date_dim,fact):
        self.cursor.executemany("""INSERT IGNORE INTO dim_artist
            VALUES (%s, %s, %s, %s)""", artist)

        self.cursor.executemany("""INSERT IGNORE INTO dim_album
            VALUES (%s, %s, %s, %s)""", album)

        self.cursor.executemany("""INSERT IGNORE INTO dim_track
            VALUES (%s, %s, %s, %s, %s, %s)""", track)

        self.cursor.executemany("""INSERT IGNORE INTO dim_date
            VALUES (%s, %s, %s, %s, %s)""", date_dim)

        self.cursor.executemany("""INSERT IGNORE INTO fact_streams
            VALUES (%s, %s, %s, %s, %s)""", fact)

        self.connection.commit()
        self.cursor.close()
        self.connection.close()