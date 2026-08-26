import csv


#uppgift 1

def read_file(filename):
    with open(filename, mode="r") as moviefile:
        csvfile = csv.reader(moviefile, delimiter = ",")
        next(csvfile)       #skips first row
        movie_file = []     
        for line in csvfile:
            print(line)
            movie_file.append(line)
        return movie_file


#uppgift 2

class Drama: 
    def __init__(self, movie):
        self.name = movie[0]
        self.rating = movie[1]
        self.actors = movie[2]
        self.viewship_rate = movie[3]
        self.genre = movie[4]
        self.director = movie[5]
        self.writer = movie[6]
        self.year = movie[7]
        self.no_of_episodes = movie[8]
        self.network = movie[9]
    
    def __str__(self):
        return self.name + ", " + self.year
    
    def __lt__(self, other):
        return float(self.rating) < float(other.rating)
    
    def get_genre(self):
        return self.genre
    
    def before_after_2020(self):
        if int(self.year) < 2020:
            return "Made before 2020."
        if int(self.year) > 2020:
            return "Made after 2020."
        else:
            return "Made in 2020. "
    

#uppgift 3

movie_info = read_file("kdrama.csv")
movie_1 = movie_info[0]
movie_2 = movie_info[1]

object_1 = Drama(movie_1)  
object_2 = Drama(movie_2)

print(object_1)  #__str__ test
print(object_2)

print(object_1.rating)  #__lt__ test
print(object_2.rating)
print(object_1 > object_2)
print(object_1 < object_2)

print(object_1.get_genre())  #get_genre test

print(object_2.before_after_2020())  #before_after_2020 test


#uppgift 4

def sort_file(filename):
    with open(filename, mode="r") as moviefile:
        csvfile = csv.reader(moviefile, delimiter = ",")
        next(csvfile)  
        movie_objects = []
        for line in csvfile:
            movie = Drama(line)
            movie_objects.append(movie)
        return movie_objects

movie_list = sort_file("kdrama.csv")


#uppgift 5

def search_rating():
    lowest_rating = input("Lowest preferred rating: ")
    print("Movies with rating " + lowest_rating + " and over:")
    for movie in movie_list:
        if float(movie.rating) >= float(lowest_rating):
            print(movie.name + " - " + movie.rating)
    
search_rating()
