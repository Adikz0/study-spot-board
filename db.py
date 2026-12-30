

list_of_spots = []



def add_spot(spot, rating, comment):
    spot_w_rating = {}
    spot_name = spot.strip()
    if len(spot_name) == 0:
        raise ValueError
    if rating < 1 or rating > 5:
        raise ValueError
    

    spot_w_rating = {"spot" : spot.strip(), "rating" : rating, "comment" : comment}
    list_of_spots.append(spot_w_rating)

def get_spots():
    return list_of_spots
    