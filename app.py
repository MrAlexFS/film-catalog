from logic import load_movies, save_movies, add_movie, mark_watched, find_by_year

DATA_FILE = 'movies.json'

def main():
    movies = load_movies(DATA_FILE)
    
    while True:
        print("\nКаталог фильмов")
        print("1. Показать все фильмы")
        print("2. Добавить фильм")
        print("3. Отметить фильм как просмотренный")
        print("4. Найти фильмы по году")
        print("0. Выход")
        
        try:
            choice = input("Выберите действие: ").strip()
        except KeyboardInterrupt:
            print("\nВыход...")
            break

        if choice == '1':
            if not movies:
                print("Каталог пуст.")
            else:
                for m in movies:
                    status = "✅" if m['watched'] else "⏳"
                    print(f"{m['id']}. {m['title']} ({m['year']}) {status}")

        elif choice == '2':
            title = input("Название фильма: ").strip()
            if not title:
                print("Название не может быть пустым.")
                continue
            try:
                year = int(input("Год выпуска: "))
                if year < 1888 or year > 2030:
                    print("Некорректный год.")
                    continue
            except ValueError:
                print("Год должен быть числом.")
                continue
            movies = add_movie(movies, title, year)
            save_movies(DATA_FILE, movies)
            print("Фильм добавлен.")

        elif choice == '3':
            try:
                movie_id = int(input("Введите ID фильма: "))
            except ValueError:
                print("ID должен быть числом.")
                continue
            before = len([m for m in movies if m['id'] == movie_id and m['watched']])
            movies = mark_watched(movies, movie_id)
            after = len([m for m in movies if m['id'] == movie_id and m['watched']])
            if after > before:
                save_movies(DATA_FILE, movies)
                print("Фильм отмечен как просмотренный.")
            else:
                print("Фильм с таким ID не найден.")

        elif choice == '4':
            try:
                year = int(input("Введите год: "))
            except ValueError:
                print("Год должен быть числом.")
                continue
            results = find_by_year(movies, year)
            if not results:
                print(f"Фильмов за {year} год не найдено.")
            else:
                for m in results:
                    status = "✅" if m['watched'] else "⏳"
                    print(f"{m['id']}. {m['title']} {status}")

        elif choice == '0':
            print("До свидания!")
            break
        else:
            print("Неверный выбор. Попробуйте снова.")

if __name__ == "__main__":
    main()