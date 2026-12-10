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

    # defines a method named get_tier. It takes only self because everything it needs is already stored on the movie.
    def get_tier(self):
        tomato_pass = self.tomatometer >= 60
        popcorn_pass = self.popcornmeter >= 60

        if tomato_pass and popcorn_pass:
            return 'Must Watch'
        elif tomato_pass or popcorn_pass:
            return 'Should Watch'
        elif self.friend_rec:
            return 'Should Watch'
        else:
            return 'Don\'t Watch'


movie1 = Movie('Paddington 2', 'Paul King', 99, 88, True, True, True)
movie2 = Movie('Split Score', 'Test Director', 80, 40, False, True, False)
movie3 = Movie('Friend Pick', 'Test Director', 30, 30, True, False, True)
movie4 = Movie('Skip It', 'Test Director', 30, 30, False, False, False)

print(movie1.title, movie1.get_tier())
print(movie2.title, movie2.get_tier())
print(movie3.title, movie3.get_tier())
print(movie4.title, movie4.get_tier())
