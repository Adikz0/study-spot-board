import pytest
from db import add_spot, get_spots

def test_blank_name():
    with pytest.raises(ValueError):
        add_spot(' ', 4, 'hihoo') 
    
def test_invalid_rating():
    with pytest.raises(ValueError):
        add_spot('library', 9, 'guh')

def test_normal_review():
    add_spot('union', 3, 'not good')
    assert {"spot" : 'union', "rating" : 3, "comment" : 'not good'} in get_spots() 
