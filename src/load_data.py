import pandas as pd
import os


def load_data(path="data/ml-100k/u.data"):
    columns = ["user_id", "item_id", "rating", "timestamp"]
    df = pd.read_csv(path, sep="\t", names=columns)
    return df

def load_movies(path="data/ml-100k/u.item"):
    movies = pd.read_csv(path, sep="|", encoding="latin-1", header=None, usecols=[0, 1], names=["item_id", "title"])
    return movies
