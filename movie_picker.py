# starts blueprint and names it Movie. Class names start with a capital letter.
class Movie:
    # defines the setup method. self always comes first. then you list each piece of data a new movie needs.
    # watched and my_rating have defaults, so they go last. Python requires parameters without defaults to come before parameters with defaults.
    def __init__(self, title, director, tomatometer, popcornmeter, friend_rec, entertaining, uplifting, watched=False, my_rating=0):
        # Each line takes a value passed in (right side) and stores it on the object (left side). Without these lines the values would disappear as soon as __init__ finished.
        self.title = title
        self.director = director
        self.tomatometer = tomatometer
        self.popcornmeter = popcornmeter
        self.friend_rec = friend_rec
        self.entertaining = entertaining
        self.uplifting = uplifting
        self.watched = watched
        self.my_rating = my_rating


movie = Movie('Paddington 2', 'Paul King', 99, 88, True, True, True)
print(movie.title)
print(movie.watched)
