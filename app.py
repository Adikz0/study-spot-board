from db import add_spot, get_spots

from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.route('/')
def study_spot_board():
    gs = get_spots()
    return render_template('index.html', spots = gs)