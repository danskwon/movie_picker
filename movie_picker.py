# Step 3: SQLite, create the database and table
# import sqlite3 loads Python's built-in SQLite tools. import always goes at the top of a file.
import sqlite3
import csv

# stores the database filename in a variable.
# Capital letters mean "constant," a value that never changes while the program runs.
# If you rename the file later, you change one line.
DB_NAME = 'movies.db'


# Step 1: The Movie class
# start blueprint and names it Movie. Class names start with a capital letter.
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

    # Step 2: Tier logic as a method
    # define a method named get_tier. It takes only self because everything it needs is already stored on the movie.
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


# Sample data with edge cases for Step 2
# movie1 = Movie('Paddington 2', 'Paul King', 99, 88, True, True, True)
# movie2 = Movie('Split Score', 'Test Director', 80, 40, False, True, False)
# movie3 = Movie('Friend Pick', 'Test Director', 30, 30, True, False, True)
# movie4 = Movie('Skip It', 'Test Director', 30, 30, False, False, False)

# Testing get_tier method with edge cases from sample data above
# print(movie1.title, movie1.get_tier())
# print(movie2.title, movie2.get_tier())
# print(movie3.title, movie3.get_tier())
# print(movie4.title, movie4.get_tier())

# Part of Step 3
# You'll use the same pattern every time you touch the database:
# 1. connect
# 2. cursor()
# 3. execute (one or more times)
# 4. commit (if you changed data)
# 5. close
def create_table():
    # opens the connection. If movies.db doesn't exist yet, SQLite creates it.
    connection = sqlite3.connect(DB_NAME)
    # makes the cursor you'll send commands through.
    # cursor is the object that carries your SQL commands to the database and brings results back.
    # connection.cursor() is a method call. It asks the connection object to
    # build and return a cursor object, and cursor = stores it in a variable
    # so you can use it on the next lines.
    cursor = connection.cursor()
    # - cursor.execute(''' ... ''') sends one SQL command.
    # - The triple quotes ''' let a string span several lines, which keeps the SQL readable.
    # - CREATE TABLE IF NOT EXISTS movies (...) creates the table, and the IF NOT EXISTS part makes it safe to run every time. Without it, the second run would crash because the table already exists.
    # - id INTEGER PRIMARY KEY AUTOINCREMENT is a whole-number ID that SQLite assigns automatically (1, 2, 3...) so you never type it.
    # - title TEXT NOT NULL means a text column that must have a value. NOT NULL blocks empty entries.
    # - INTEGER columns hold whole numbers, including the 0/1 booleans.
    # - DEFAULT 0 on watched and my_rating matches your Python defaults: unwatched, unrated.
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS movies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            director TEXT NOT NULL,
            tomatometer INTEGER NOT NULL,
            popcornmeter INTEGER NOT NULL,
            friend_rec INTEGER NOT NULL,
            entertaining INTEGER NOT NULL,
            uplifting INTEGER NOT NULL,
            watched INTEGER NOT NULL DEFAULT 0,
            my_rating INTEGER NOT NULL DEFAULT 0
        )
    ''')
    # - connection.commit() saves the changes
    connection.commit()
    # - connection.close() closes the connection. Always close it when done
    connection.close()


# More testing for Step 3
# create_table()
# print('Database ready')


def save_movie(movie):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute(
        '''
        INSERT INTO movies
        (title, director, tomatometer, popcornmeter, friend_rec,
         entertaining, uplifting, watched, my_rating)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''',
        (
            movie.title,
            movie.director,
            movie.tomatometer,
            movie.popcornmeter,
            int(movie.friend_rec),
            int(movie.entertaining),
            int(movie.uplifting),
            int(movie.watched),
            int(movie.my_rating),
        ),
    )
    connection.commit()
    connection.close()


def load_movies():
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute(
        '''
        SELECT title, director, tomatometer, popcornmeter, friend_rec,
               entertaining, uplifting, watched, my_rating
        FROM movies
        '''
    )
    # pulls all the results into a list of tuples, one tuple per movie, columns in the order you listed.
    rows = cursor.fetchall()
    # comes right after fetching, since we have the data and no longer need the connection.
    connection. close()

    movies = []
    for row in rows:
        movie = Movie(
            row[0],
            row[1],
            row[2],
            row[3],
            bool(row[4]),
            bool(row[5]),
            bool(row[6]),
            bool(row[7]),
            row[8],
        )
        movies.append(movie)
    return movies


def movie_exists(title):
    connection = sqlite3.connect(DB_NAME)
    cursor = connection.cursor()
    cursor.execute('SELECT 1 FROM movies WHERE title = ?', (title,))
    found = cursor.fetchone()
    connection.close()
    return found is not None


def import_from_csv(filename):
    added = 0
    skipped = 0
    with open(filename, newline='', encoding='utf-8') as file:
        reader = csv.DictReader(file)
        for row in reader:
            title = row['title'].strip()
            if movie_exists(title):
                skipped += 1
                continue
            movie = Movie(
                title,
                row['director'].strip(),
                int(row['tomatometer']),
                int(row['popcornmeter']),
                row['friend_rec'].strip().lower() == 'yes',
                row['entertaining'].strip().lower() == 'yes',
                row['uplifting'].strip().lower() == 'yes',
            )
            save_movie(movie)
            added += 1
    print(f'Imported {added} movies, skipped {skipped} duplicates.')


def main():
    create_table()
    import_from_csv('movies.csv')
    for movie in load_movies():
        print(movie.title, movie.get_tier())


# the guard and the call that starts the program.
if __name__ == '__main__':
    main()
