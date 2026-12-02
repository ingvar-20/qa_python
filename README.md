# qa_python - 4 спринт

Здесь находится класс `BooksCollector` и мои юнит-тесты для него

## Что сделано в рамках выполнения финального задания спринта №4:

- Исправлена ошибка в тесте-примере (метод `get_books_rating` заменен на `get_books_genre`).
- Написано 13 тестовых функций, которые содержат 15 проверок assert.
- Применена параметризация.
- На каждый метод написан минимум один тест.

## Описание юнит-тестов:

1. `test_add_new_book_add_two_books` - проверяет, что метод `add_new_book` корректно добавляет две разные книги в словарь.
2. `test_add_new_book_valid_and_invalid_length` — параметризация (3 набора данных) для `add_new_book`. Проверяет, что книга с названием ровно 40 символов добавляется, а с 41 символом или пустой строкой — нет.
3. `test_set_book_genre_success` — проверяет, что метод `set_book_genre` успешно устанавливает жанр для добавленной книги.
4. `test_get_book_genre_success` — проверяет, что метод `get_book_genre` возвращает правильный жанр по названию книги.
5. `test_get_books_with_specific_genre_returns_correct_books` — проверяет, что `get_books_with_specific_genre` возвращает список только тех книг, которые соответствуют запрошенному жанру.
6. `test_get_books_genre_returns_dictionary` — проверяет, что метод `get_books_genre` возвращает ожидаемый словарь с книгами.
7. `test_get_books_for_children_excludes_age_rated_genres` — проверяет, что метод `get_books_for_children` не включает книги с возрастным рейтингом (Ужасы, Детективы) в список для детей.
8. `test_add_book_in_favorites_success` — проверяет, что метод `add_book_in_favorites` успешно добавляет книгу в список избранного.
9. `test_add_book_in_favorites_not_in_books_genre` — негативная проверка: метод `add_book_in_favorites` не добавляет книгу, если её нет в основном словаре `books_genre`.
10. `test_delete_book_from_favorites_success` — проверяет, что метод `delete_book_from_favorites` успешно удаляет книгу из избранного.
11. `test_get_list_of_favorites_books_returns_list` — проверяет, что метод `get_list_of_favorites_books` возвращает корректный список избранных книг.
12. `test_add_book_in_favorites_no_duplicates` — проверяет, что метод `add_book_in_favorites` не добавляет одну и ту же книгу в избранное дважды.
13. `test_set_book_genre_invalid_genre_not_set` — негативная проверка: метод `set_book_genre` игнорирует попытку установить жанр, которого нет в списке доступных жанров.

## Покрытие методов класса `BooksCollector`:

- `add_new_book` - проверки 1, 2
- `set_book_genre` - проверки 3, 13
- `get_book_genre` - проверка 4
- `get_books_with_specific_genre` - проверка 5
- `get_books_genre` - проверка 6
- `get_books_for_children` - проверка 7
- `add_book_in_favorites` - проверки 8, 9, 12
- `delete_book_from_favorites` - проверка 10
- `get_list_of_favorites_books` - проверка 11

## Как запустить тесты

pytest -v tests.py
