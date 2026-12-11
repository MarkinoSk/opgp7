import json
import urllib.request
import psutil

# pip install psutil
class Util:
    @staticmethod
    def get_memory_usage():
        process = psutil.Process()
        return f"{process.memory_info().rss / 1024 ** 2:.2f} MB"

    @staticmethod
    def read_url(url):
        print("Downloading " + url + "...")
        req = urllib.request.Request(url)
        with urllib.request.urlopen(url) as response:
            return response.read().decode('utf-8')

    @staticmethod
    def read_file(fname):
        print("Reading " + fname + "...")
        with open(fname, "r", encoding="utf-8") as file:
            return file.read()

class Movie:
    def __init__(self, title, year, cast = None, genres = None, extract = None, **kwargs):
        self._title = title
        self._year = year
        self._cast = cast
        self._genres = genres
        self._extract = extract

    def __str__(self):
        return f"{self._title} {self._year} {self._genres}"

    @classmethod
    def from_dict(cls, data):
        return cls(**data)


class DB:
    def __init__(self, movies_str):
        self._raw = movies_str
        movies = json.loads(movies_str)
        self._movies = movies
        # index podľa názvu
        self._title_index = {}
        for item in movies:
            title = item["title"]
            if title not in self._title_index:
                self._title_index[title] = []
            self._title_index[title].append(Movie.from_dict(item))
        self._actor_index = {}
        for item in movies:
            actors = item.get("cast", [])
            for actor in actors:
                if actor not in self._actor_index:
                    self._actor_index[actor] = []
                self._actor_index[actor].append(Movie.from_dict(item))

    def by_title(self, title):
        return self._title_index[title]
    def by_actor(self, actor):
        return self._actor_index[actor]

    def actors_movies(self, actor):
        print(f"filmy herca {actor}")
        for movie in self._actor_index[actor]:
            print(movie)



# url = "https://raw.githubusercontent.com/prust/wikipedia-movie-data/master/movies.json"
# s = Util.read_url(url)
# db = DB(s)
# filmy = db.by_title("Zombieland")
# print(", ".join(str(film) for film in filmy))

url = "https://raw.githubusercontent.com/prust/wikipedia-movie-data/master/movies.json"
s = Util.read_url(url)
db = DB(s)
db.actors_movies("Leonardo DiCaprio")



