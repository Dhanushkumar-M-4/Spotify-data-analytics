from scripts.load_data import Load

def run_etl():

    load = Load()
    artists  = [
    "A. R. Rahman",
    "S. P. Balasubrahmanyam",
    "T. M. Soundararajan",
    "Ilaiyaraaja",
    "Shreya Ghoshal",
    "Sid Sriram",
    "Haricharan",
    "Hariharan",
    "Anirudh Ravichander",
    "Vijay Yesudas",
    "Yuvan Shankar Raja",
    "Swetha Mohan",
    "Sadhana Sargam",
    "Saindhavi",
    "Devan Ekambaram",
    " Chinmayi Sripaada",
    "Pradeep Kumar",
    "Rajesh Vaidhya",
    "Anthony Daasan",
    ]

    artist, album, track_data, date_dim, fact = load.transform(queries=artists, limit=1)
    load.insert_tracks(artist, album, track_data, date_dim, fact)

    print("ETL run completed!")
run_etl()