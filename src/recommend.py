import numpy as np

def recommend_movies(model, user_id, user_item_matrix, n_recommendations=5):
    distances, indices = model.kneighbors(
        user_item_matrix.loc[[user_id]], n_neighbors=n_recommendations+1
    )
    similar_users = indices.flatten()[1:]  # исключаем самого пользователя
    print(f"Похожие пользователи для user {user_id}: {similar_users}")
