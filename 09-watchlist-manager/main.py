def show_movies(movies):
    if not movies:
        print("Your watchlist is empty.")
        return

    print("\n----- Watchlist -----")
    for index, movie in enumerate(movies, start=1):
        print(f"{index}. {movie}")


def add_movie(movies):
    movie = input("Enter the movie name: ").strip()

    if movie:
        movies.append(movie)
        print(f'"{movie}" was added to your watchlist.')
    else:
        print("Movie name cannot be empty.")


def remove_movie(movies):
    movie = input("Enter the movie name to remove: ").strip()

    if movie in movies:
        movies.remove(movie)
        print(f'"{movie}" was removed from your watchlist.')
    else:
        print(f'"{movie}" was not found in your watchlist.')


def main():
    movies = []

    while True:
        print("\n----- Watchlist Manager -----")
        print("1. Show movies")
        print("2. Add a movie")
        print("3. Remove a movie")
        print("4. Exit")

        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            show_movies(movies)
        elif choice == "2":
            add_movie(movies)
        elif choice == "3":
            remove_movie(movies)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid selection. Please choose 1-4.")


if __name__ == "__main__":
    main()
