#!/usr/bin/env python3
"""
Тесты для скрипта анализа рейтингов
"""

import pytest
import tempfile
import os
from main import read_csv_files, calculate_average_ratings, generate_report


def create_test_csv(content):
    """
    Создает временный CSV файл для тестирования
    """
    with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False
                                     ) as f:
        f.write(content)
        return f.name


class TestBrandAnalysis:
    """Тесты анализа брендов"""

    def test_read_csv_files_basic(self):
        """Тест чтения базового CSV файла"""
        csv_content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
galaxy s23 ultra,samsung,1199,4.8
redmi note 12,xiaomi,199,4.6"""

        file_path = create_test_csv(csv_content)

        try:
            brand_ratings = read_csv_files([file_path])

            # Проверяем, что все бренды прочитаны
            assert set(brand_ratings.keys()) == {'apple', 'samsung', 'xiaomi'}

            # Проверяем рейтинги
            assert brand_ratings['apple'] == [4.9]
            assert brand_ratings['samsung'] == [4.8]
            assert brand_ratings['xiaomi'] == [4.6]

        finally:
            os.unlink(file_path)

    def test_read_csv_files_multiple_products(self):
        """Тест чтения файла с несколькими товарами одного бренда"""
        csv_content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
iphone 14,apple,899,4.7
galaxy s23,samsung,799,4.5"""

        file_path = create_test_csv(csv_content)

        try:
            brand_ratings = read_csv_files([file_path])

            # Проверяем, что у apple два рейтинга
            assert brand_ratings['apple'] == [4.9, 4.7]
            assert brand_ratings['samsung'] == [4.5]

        finally:
            os.unlink(file_path)

    def test_calculate_average_ratings(self):
        """Тест расчета средних рейтингов"""
        # Тестовые данные
        brand_ratings = {
            'apple': [4.9, 4.7, 4.8],  # Среднее: 4.8
            'samsung': [4.5, 4.9],      # Среднее: 4.7
            'xiaomi': [4.6]             # Среднее: 4.6
        }

        results = calculate_average_ratings(brand_ratings)

        # Проверяем количество результатов
        assert len(results) == 3

        # Проверяем сортировку (по убыванию рейтинга)
        assert results[0]['brand'] == 'apple'
        assert results[0]['average_rating'] == 4.8

        assert results[1]['brand'] == 'samsung'
        assert results[1]['average_rating'] == 4.7

        assert results[2]['brand'] == 'xiaomi'
        assert results[2]['average_rating'] == 4.6

    def test_generate_report(self):
        """Тест генерации отчета"""
        results = [
            {'brand': 'apple', 'average_rating': 4.8},
            {'brand': 'samsung', 'average_rating': 4.7}
        ]

        report = generate_report(results)

        # Проверяем, что отчет содержит нужные данные
        assert 'apple' in report
        assert '4.8' in report
        assert 'samsung' in report
        assert '4.7' in report

    def test_invalid_rating_handling(self):
        """Тест обработки некорректных рейтингов"""
        csv_content = """name,brand,price,rating
iphone 15 pro,apple,999,4.9
invalid product,samsung,1199,invalid
redmi note 12,xiaomi,199,4.6"""

        file_path = create_test_csv(csv_content)

        try:
            brand_ratings = read_csv_files([file_path])

            # Должны быть обработаны только валидные строки
            assert 'apple' in brand_ratings
            assert 'xiaomi' in brand_ratings
            # Пропущен из-за невалидного рейтинга
            assert 'samsung' not in brand_ratings

        finally:
            os.unlink(file_path)


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
