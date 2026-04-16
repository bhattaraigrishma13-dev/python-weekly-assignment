def get_movie_details():
    title = input("Enter movie title:")
    director = input("Enter director:")
    year = int(input("Enter release year:"))
    rating= float(input("Enter rating:"))
    return{
        "Title": title,
        "Director": director,
        "Year": year,
        "Rating": rating
    }
movies = []
for i in range(3):
    print(f"\nEnter details for movie {i+1}")
    movie = get_movie_details()
    movies.append(movie)
print("\n Movie Details:\n")
for i, movie in enumerate(movies, start=1):
    print(f"Movie {i}:")
    print(f"Title : {movie['Title']}")
    print(f"Director : {movie['Director']}")
    print(f"Year : {movie['Year']}")
    print(f"Rating : {movie['Rating']}")
    print("-" * 30)
    

