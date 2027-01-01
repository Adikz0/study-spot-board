# UMass Study spot board

- My project allows users to add study spots around the UMass Amherst campus, rate them from 1-5 and leave an optional comment.
- I built this mainly to understand Flask and PostgreSQL better, and how everything fits together to give the user a finished product.


## Tech stack
Python, Flask, PostgreSQL, psycopg[binary], python-dotenv, pytest

## Setup
1. Clone the repo and go into the folder:
   git clone https://github.com/Adikz0/study-spot-board.git
2. Install dependencies: pip install -r requirements.txt
3. Create a PostgreSQL database and run schema.sql in it.
4. Create a .env file with your connection string:
   DATABASE_URL=postgresql://user:password@localhost:5432/your_db
5. Start the app: flask run

## Tests
Tests for insert logic are in test_db.py

To run a test : pytest [filename]

## Screenshot
<img width="1092" height="270" alt="image" src="https://github.com/user-attachments/assets/7bc79e7a-0cd9-44d5-b5f5-f62c10f6b698" />

## Future plans
User accounts, being able to edit and delete your entries

- Sorting the list by rating
- Fixing duplicate rows in the main application, along with testing
