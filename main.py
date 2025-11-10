import pandas as pd
import numpy as np

data = pd.read_csv("movies_metadata.csv")

print(data.head())
print(data.info())

#Weighted Rating Formula - (v/v+m)*R + (m/v+m)*C
'''
v is the number of votes (vote_count)
m is the minimum votes required to be listed in chart
R is the average rating for the movie (vote_average)
C is the mean vote across the whole report

'''

c = data["vote_average"].mean()
print(c)

m = data["vote_count"].quantile(0.75) 
print(m)

q_movies =data.loc[data["vote_count"]>= m]

print(q_movies)

def Weighted_Rating(movies):
    v = movies["vote_count"]
    r = movies["vote_average"]
    return ((v/(v+m))*r) + ((m/(v+m))*c)

q_movies["score"] = q_movies.apply(Weighted_Rating,axis = 1)
print(q_movies["score"])