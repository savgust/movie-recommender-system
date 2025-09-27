from src.load_data import load_data, load_movies
from src.eda import explore_data
from src.preprocessing import preprocess_data
from src.model import build_model
from src.evaluation import evaluate_model
from src.recommend import recommend_movies
from src.visualize import plot_ratings
from src.analysis import top_10_movies, user_activity, recommend_movies



df = load_data()
movies = load_movies()

# Объединим рейтинги с названиями фильмов
df = df.merge(movies, on="item_id")



def main():
    df = load_data()
    movies = load_movies()
    df = df.merge(movies, on="item_id")  # добавили названия фильмов
    print(df.head())

# Топ-10 фильмов с графиком
top_10_movies(df)

# Активность пользователей
user_activity(df)

# Рекомендации для конкретного пользователя (например, user_id = 1)
recommend_movies(df, user_id=1)


if __name__ == "__main__":
    main()
