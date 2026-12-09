import pandas as pd  # type: ignore[import-untyped]

df = pd.read_csv("/home/st1807-11/technifutur/01_data/demo01/pandas/netflix_titles.csv")


print(df.shape)
df.info()
print(df["type"].value_counts())

# fILTRER  les films sortis dans les années 1990
films_90 = df[(df["type"] == "Movie") & df["release_year"].between(1990, 1999)]
print("Films années 1990 :", len(films_90))

# Ecart
print(df["release_year"].mean())
print(df["release_year"].median())

q1 = df["release_year"].quantile(0.25)
q3 = df["release_year"].quantile(0.75)
iqr = q3 - q1
seuil_bas = q1 - 1.5 * iqr
