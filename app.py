from db import add_spot, get_spots

from flask import Flask
from flask import render_template,request,redirect


app = Flask(__name__)

@app.route('/')
def study_spot_board():
    gs = get_spots()
    return render_template('index.html', spots = gs)

@app.route('/add', methods=['POST'])

def submit_spot():
    spot = request.form['spot']
    comment = request.form['comment']
    try:
        rating = int(request.form['rating'])
        add_spot(spot,rating, comment)
    except ValueError:
        return "Enter a spot name and a rating from 1 to 5", 400

    return redirect('/')