import csv

def read_file(filename):
    with open(filename, mode="r") as moviefile:
        csvfile = csv.reader(moviefile, delimiter = ",")
        next(csvfile)
        movies = []
        for line in csvfile:
            movies.append(line)
        return movies

all_movies = read_file("kdrama.csv")

class Drama: 
    def __init__(self, ):
        self.name = self[0]
        self.rating = self[1]
        self.actors = self[2]
        self.viewship_rate = self[3]
        self.genre = self[4]
        self.director = self[5]
        self.writer = self[6]
        self.year = self[7]
        self.no_of_episodes = self[8]
        self.network = self[9]
    
    def __str__(self):
        return self.name + "," + self.year
    
    def __lt__(self, other):
        return float(self.rating) < float(other.rating)
    
    def genre(self):
        return self.genre
    
    def age(self):
        if int(self.year) < 2020:
            return "Made before 2020."
        else:
            return "Made after 2020."
    

movie1 = Drama(all_movies[0])

#Drama(all_movies[1])
