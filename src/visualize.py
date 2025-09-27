import matplotlib
matplotlib.use("Agg")  # используем backend без GUI
import matplotlib.pyplot as plt

def plot_ratings(df):
    df["rating"].hist(bins=5)
    plt.xlabel("Рейтинг")
    plt.ylabel("Количество")
    plt.title("Распределение рейтингов фильмов")
    plt.savefig("outputs/ratings_distribution.png")  # сохраняем в файл
    plt.close()
    print("✅ График сохранён в outputs/ratings_distribution.png")

def top_10_movies(df):
    top10 = df.groupby("title").size().sort_values(ascending=False).head(10)
    top10.plot(kind="barh", color="skyblue")
    plt.xlabel("Количество оценок")
    plt.ylabel("Фильм")
    plt.title("Топ-10 самых популярных фильмов")
    plt.gca().invert_yaxis()  # чтобы самый популярный был сверху
    plt.tight_layout()
    plt.savefig("outputs/top_10_movies.png")
    plt.close()
    print("✅ График сохранён в outputs/top_10_movies.png")
