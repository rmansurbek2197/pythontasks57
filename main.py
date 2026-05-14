class Movie:
    def __init__(self, title, genre, rating):
        self.title = title
        self.genre = genre
        self.rating = rating

class User:
    def __init__(self, name):
        self.name = name
        self.watched_movies = []
        self.favorite_movies = []

    def watch_movie(self, movie):
        self.watched_movies.append(movie)

    def add_favorite(self, movie):
        self.favorite_movies.append(movie)

class MovieRecommender:
    def __init__(self):
        self.movies = []
        self.users = []

    def add_movie(self, movie):
        self.movies.append(movie)

    def add_user(self, user):
        self.users.append(user)

    def recommend(self, user):
        recommended_movies = []
        for movie in self.movies:
            if movie not in user.watched_movies and movie.genre in [m.genre for m in user.favorite_movies]:
                recommended_movies.append(movie)
        return recommended_movies

movie1 = Movie("Inception", "Action", 9)
movie2 = Movie("The Shawshank Redemption", "Drama", 9)
movie3 = Movie("The Dark Knight", "Action", 9)
movie4 = Movie("12 Angry Men", "Drama", 9)
movie5 = Movie("Schindler's List", "Drama", 9)

user1 = User("John")
user1.watch_movie(movie1)
user1.add_favorite(movie1)
user1.add_favorite(movie2)

recommender = MovieRecommender()
recommender.add_movie(movie1)
recommender.add_movie(movie2)
recommender.add_movie(movie3)
recommender.add_movie(movie4)
recommender.add_movie(movie5)
recommender.add_user(user1)

recommended = recommender.recommend(user1)
for movie in recommended:
    print(movie.title, movie.genre, movie.rating)

class MovieRater:
    def __init__(self):
        self.movies = []
        self.ratings = {}

    def add_movie(self, movie):
        self.movies.append(movie)
        self.ratings[movie.title] = []

    def add_rating(self, movie, rating):
        self.ratings[movie.title].append(rating)

    def get_average_rating(self, movie):
        return sum(self.ratings[movie.title]) / len(self.ratings[movie.title])

rater = MovieRater()
rater.add_movie(movie1)
rater.add_movie(movie2)
rater.add_rating(movie1, 9)
rater.add_rating(movie1, 8)
rater.add_rating(movie2, 9)
rater.add_rating(movie2, 8)

print(rater.get_average_rating(movie1))
print(rater.get_average_rating(movie2))

def calculate_similarity(user1, user2):
    common_movies = set(user1.watched_movies) & set(user2.watched_movies)
    similarity = len(common_movies) / len(set(user1.watched_movies) | set(user2.watched_movies))
    return similarity

user2 = User("Jane")
user2.watch_movie(movie1)
user2.watch_movie(movie3)

similarity = calculate_similarity(user1, user2)
print(similarity)