import matplotlib.pyplot as plt

def top_10_movies(df, save_path="outputs/top_10_movies.png"):
    top_movies = df.groupby("title")["rating"].mean().sort_values(ascending=False).head(10)
    print("\nТоп-10 фильмов по среднему рейтингу:")
    print(top_movies)

    # Построим график
    top_movies.plot(kind="barh", color="skyblue", figsize=(10,6))
    plt.xlabel("Средний рейтинг")
    plt.ylabel("Фильм")
    plt.title("Топ-10 фильмов по среднему рейтингу")
    plt.gca().invert_yaxis()  # чтобы самый высокий был сверху
    plt.tight_layout()
    plt.savefig(save_path)
    print(f"✅ График топ-10 фильмов сохранён в {save_path}")

    return top_movies


def user_activity(df, save_path="outputs/user_activity.png"):
    activity = df.groupby("user_id")["rating"].count().sort_values(ascending=False)

    # Построим график
    activity.plot(kind="hist", bins=30, color="orange", figsize=(10, 6))
    plt.xlabel("Количество оценок")
    plt.ylabel("Количество пользователей")
    plt.title("Активность пользователей")
    plt.tight_layout()
    plt.savefig(save_path)
    print(f"✅ График активности пользователей сохранён в {save_path}")


def recommend_movies(df, user_id, n=5):
    # Считаем средний рейтинг фильмов
    movie_mean = df.groupby("title")["rating"].mean()

    # Получаем фильмы, которые пользователь уже оценил
    user_movies = df[df["user_id"] == user_id]["title"].tolist()

    # Отбираем фильмы, которые пользователь не смотрел
    recommendations = movie_mean.drop(user_movies).sort_values(ascending=False).head(n)

    print(f"\nРекомендации для пользователя {user_id}:")
    print(recommendations)
    return recommendations
