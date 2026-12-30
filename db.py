import os
from dotenv import load_dotenv
import psycopg
from psycopg.rows import dict_row

load_dotenv()
db_url = os.getenv("DATABASE_URL")







def add_spot(spot, rating, comment):
    


   
    spot_name = spot.strip()
    if len(spot_name) == 0:
        raise ValueError
    if rating < 1 or rating > 5:
        raise ValueError

    with psycopg.connect(db_url) as conn:
        conn.execute( """INSERT INTO spots(spot, rating, comment) VALUES(%s, %s, %s)""", (spot_name, rating, comment))
        





   

def get_spots():
    with psycopg.connect(db_url, row_factory=dict_row) as conn:
        result = conn.execute("""SELECT spot, rating, comment FROM spots""")
    
        return result.fetchall()
    