from exercises import *
import shutil
from datetime import datetime
from collections import deque
import random

def test_is_third_tuesday():    
    assert ~is_third_tuesday("2020-07-14")
    assert ~is_third_tuesday("2012-07-01")
    assert ~is_third_tuesday("2020-07-15")
    assert ~is_third_tuesday("2020-08-17")
    assert is_third_tuesday("2020-07-21")
    assert is_third_tuesday("2020-08-18")
    assert is_third_tuesday("2020-09-15")
    assert is_third_tuesday("2020-10-20")

def test_files_in_dir():
    try:
        os.mkdir('test_files_in_dir')
    except:
        shutil.rmtree('test_files_in_dir', ignore_errors=True)
        os.mkdir('test_files_in_dir')
    direct = os.path.join(os.getcwd(), "test_files_in_dir")
    f0 = files_in_dir(direct)
    with open(os.path.join(direct, 'file1.txt'), 'w') as f:
        f.write('hello')
    f1 = files_in_dir(direct)
    os.mkdir(os.path.join(direct, "direct1"))
    os.mkdir(os.path.join(direct, "direct2"))
    os.mkdir(os.path.join(direct, "direct3"))
    f2 = files_in_dir(direct)
    files = [ os.path.join(direct, "tutu"), os.path.join(direct, "haha"), os.path.join(direct, "bebe") ]
    for file in files:
        open(file, 'w').close()
    f3 = files_in_dir(direct)
    shutil.rmtree(direct, ignore_errors=True)
    assert set(f0) == set([])
    assert set(f1) == set(["file1.txt"])
    assert set(f2) == set(["file1.txt"])
    assert set(f3) == set(["file1.txt", "tutu", "haha", "bebe"])

def test_permutations():
    assert set(permutations(set("ABCA")))==set([('C', 'A', 'B'), ('C', 'B', 'A'), ('A', 'C', 'B'), ('A', 'B', 'C'), ('B', 'C', 'A'), ('B', 'A', 'C')])
    assert len(permutations(set(range(5))))==120
    assert set(permutations(set("AB"))) == set([('A', 'B'), ('B', 'A')])
    assert set(permutations("ABA")) == set([('A', 'A', 'B'), ('B', 'A', 'A'), ('A', 'B', 'A')])

def test_ball_volume():
    assert ball_volume(0) == 0
    assert abs( ball_volume(0.5) - 0.523598) < 1e-6
    assert abs( ball_volume(1) - 4.18879 ) < 1e-5
    assert abs( ball_volume(2) - 33.51032 ) < 1e-5
    assert abs( ball_volume(5) - 523.59878 ) < 1e-5

def test_binary2decimal():
    assert binary2decimal(0) == 0
    assert abs( binary2decimal(101) - 5 ) < 1e-5
    assert abs( binary2decimal(11) - 3 ) < 1e-5
    assert abs( binary2decimal(10) - 2 ) < 1e-5
    assert abs( binary2decimal(11111111111) - 2047 ) < 1e-5

def test_popular_word():
    assert popular_word("The first, the second, the third") == 'the'
    assert popular_word("A b c d e f g c b a b") == 'b'
    assert popular_word("The first, The second, the third") == 'The'
    assert popular_word("SOS HEP HEP HEP HEP HEP SOS") == 'HEP'
    text = """The Python Software Foundation (PSF) is a 501(c)(3) non-profit 
corporation that holds the intellectual property rights behind
the Python programming language. We manage the open source licensing 
for Python version 2.1 and later and own and protect the trademarks 
associated with Python. We also run the North American PyCon conference 
annually, support other Python conferences around the world, and 
fund Python related development with our grants program and by funding 
special projects. Python! Python!"""
    assert popular_word(text) == 'Python'

def test_random_choice():
    args = [([1, 2, 3, 4, 5], 2), (list(range(1000)), 1000), (["Say", "yes", "!"], 2), (["Say", "yes", "!"], 5)]
    for l,n in args:
        r = random_choice(l, n)
        if len(l)>=n:
            assert len(set(r)) == len(r)
            assert len(r) == n
            assert set(r).difference(set(l)) == set()
        else:
            assert r is None 

def test_parse_nobel_json():
    assert set( parse_nobel_json(2018) ) == set(['Ashkin', 'Mourou', 'Strickland'])
    assert set( parse_nobel_json(1909) ) == set(['Marconi', 'Braun'])
    assert parse_nobel_json(2055) is None
    assert set( parse_nobel_json(2003) ) == set(['Abrikosov', 'Ginzburg', 'Leggett'])
    assert parse_nobel_json(1005) is None
    assert set( parse_nobel_json(1903) ) == set(['Becquerel', 'Curie', 'Curie'])
    assert set( parse_nobel_json(1901) ) == set(['Röntgen'])

def test_calculate_age():
    today = datetime.today()
    assert calculate_age("2008-07-15") == (today.year-2008-1 if (today.month, today.day) < (7, 15) else today.year-2008)
    assert calculate_age("1987-01-31") == (today.year-1987-1 if (today.month, today.day) < (1, 31) else today.year-1987)
    for month in range(1, 13):
        assert calculate_age(f"1997-{month:02d}-01") == (today.year-1997-1 if (today.month, today.day) < (month, 1) else today.year-1997)
    for day in range(1, 32):
        assert calculate_age(f"1997-12-{day:02d}") == (today.year-1997-1 if (today.month, today.day) < (12, day) else today.year-1997)
    
def test_iterable_deque():
    assert iterable_deque([1, 2, 3]) == deque([10, 1, 2, 3])
    assert iterable_deque(('a', 'b', 'c')) == deque([10, 'a', 'b', 'c'])
    assert iterable_deque("PYT") == deque([10, 'P', 'Y', 'T'])
