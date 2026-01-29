import mysql.connector
class Schema:

    def __init__(self):
        self.connection = mysql.connector.connect(
            host="localhost",
            user="root",
            passwd="project@123",
            database="Spotify_analytics"
        )
        self.cursor = self.connection.cursor()

    def create_tables(self,query):
        self.cursor.execute(query)
        self.connection.commit()

schema = Schema()
schema.create_tables("""
    CREATE TABLE IF NOT EXISTS dim_artist (
    artist_id VARCHAR(50) PRIMARY KEY,
    artist_name VARCHAR(255),
    followers INT,
    popularity INT
);

    """)

schema.create_tables("""
    CREATE TABLE IF NOT EXISTS dim_album (
    album_id VARCHAR(50) PRIMARY KEY,
    album_name VARCHAR(255),
    release_date DATE,
    total_tracks INT
);

    """)

schema.create_tables("""
        CREATE TABLE IF NOT EXISTS dim_track (
    track_id VARCHAR(50) PRIMARY KEY,
    track_name VARCHAR(255),
    album_id VARCHAR(50),
    artist_id VARCHAR(50),
    duration_ms INT,
    explicit BOOLEAN
);
""")

schema.create_tables("""
    CREATE TABLE IF NOT EXISTS dim_date (
    date_id DATE PRIMARY KEY,
    year INT,
    month INT,
    day INT,
    weekday VARCHAR(20)
);

""")
schema.create_tables("""
    CREATE TABLE IF NOT EXISTS fact_streams (
    track_id VARCHAR(50),
    artist_id VARCHAR(50),
    album_id VARCHAR(50),
    date_id DATE,
    popularity INT,
    PRIMARY KEY (track_id, date_id)
);

""")