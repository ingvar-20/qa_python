import pytest
from main import BooksCollector


class TestBooksCollector:


    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()
        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')
        # get_books_rating заменен на get_books_genre
        assert len(collector.get_books_genre()) == 2

    @pytest.mark.parametrize("book_name, expected_len", [
        ("А" * 40, 1),
        ("А" * 41, 0),
        ("", 0)
    ])
    def test_add_new_book_valid_and_invalid_length(self, book_name, expected_len):
        collector = BooksCollector()
        collector.add_new_book(book_name)
        assert len(collector.get_books_genre()) == expected_len

    def test_set_book_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book('Изгоняющий дьявола')
        collector.set_book_genre('Изгоняющий дьявола', 'Ужасы')
        assert collector.get_books_genre().get('Изгоняющий дьявола') == 'Ужасы'

    def test_get_book_genre_success(self):
        collector = BooksCollector()
        collector.add_new_book('Матрица')
        collector.set_book_genre('Матрица', 'Фантастика')
        assert collector.get_book_genre('Матрица') == 'Фантастика'

    def test_get_books_with_specific_genre_returns_correct_books(self):
        collector = BooksCollector()
        collector.add_new_book('Сияние')
        collector.add_new_book('Матрица')
        collector.set_book_genre('Сияние', 'Ужасы')
        collector.set_book_genre('Матрица', 'Фантастика')
        assert collector.get_books_with_specific_genre('Ужасы') == ['Сияние']

    def test_get_books_genre_returns_dictionary(self):
        collector = BooksCollector()
        collector.add_new_book('Ведьмак')
        assert collector.get_books_genre() == {'Ведьмак': ''}

    def test_get_books_for_children_excludes_age_rated_genres(self):
        collector = BooksCollector()
        collector.add_new_book('Шрек')
        collector.add_new_book('Пила')
        collector.set_book_genre('Шрек', 'Мультфильмы')
        collector.set_book_genre('Пила', 'Ужасы')
        assert collector.get_books_for_children() == ['Шрек']

    def test_add_book_in_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        assert 'Гарри Поттер' in collector.get_list_of_favorites_books()

    def test_add_book_in_favorites_not_in_books_genre(self):
        collector = BooksCollector()
        collector.add_book_in_favorites('Несуществующая книга')
        assert len(collector.get_list_of_favorites_books()) == 0

    def test_delete_book_from_favorites_success(self):
        collector = BooksCollector()
        collector.add_new_book('Властелин колец')
        collector.add_book_in_favorites('Властелин колец')
        collector.delete_book_from_favorites('Властелин колец')
        assert 'Властелин колец' not in collector.get_list_of_favorites_books()

    def test_get_list_of_favorites_books_returns_list(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        assert collector.get_list_of_favorites_books() == ['Гарри Поттер']

    def test_add_book_in_favorites_no_duplicates(self):
        collector = BooksCollector()
        collector.add_new_book('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        collector.add_book_in_favorites('Гарри Поттер')
        assert len(collector.get_list_of_favorites_books()) == 1

    def test_set_book_genre_invalid_genre_not_set(self):
        collector = BooksCollector()
        collector.add_new_book('Изгоняющий дьявола')
        collector.set_book_genre('Изгоняющий дьявола', 'Неизвестный жанр')
        assert collector.get_book_genre('Изгоняющий дьявола') == ''
