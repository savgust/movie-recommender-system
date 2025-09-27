from sklearn.neighbors import NearestNeighbors
import pandas as pd


def build_model(df):
    # создаём user-item матрицу
    user_item_matrix = df.pivot(index="user_id", columns="item_id", values="rating").fillna(0)

    # используем kNN
    model = NearestNeighbors(metric="cosine", algorithm="brute")
    model.fit(user_item_matrix)
    return model, user_item_matrix
