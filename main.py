import argparse
import csv
from collections import defaultdict
from tabulate import tabulate


def read_csv_files(file_paths):
    """
    Читает данные из всех CSV файлов
    - Используем defaultdict для автоматического создания
      списков для новых брендов
    - Проходим по всем файлам и собираем все рейтинги по брендам
    """
    brand_ratings = defaultdict(list)

    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                # CSV reader автоматически разбирает строки в словари
                reader = csv.DictReader(file)
                for row in reader:
                    try:
                        brand = row['brand']
                        rating = float(row['rating'])
                        brand_ratings[brand].append(rating)
                    except (KeyError, ValueError):
                        # Пропускаем строки с ошибками
                        continue
        except FileNotFoundError:
            print(f"Ошибка: файл {file_path} не найден")
        except Exception as e:
            print(f"Ошибка при чтении файла {file_path}: {e}")

    return brand_ratings


def calculate_average_ratings(brand_ratings):
    """
    Вычисляет средний рейтинг для каждого бренда
    - Для каждого бренда считаем среднее арифметическое его рейтингов
    - Округляем до 2 знаков после запятой
    - Сортируем по убыванию рейтинга
    """
    results = []

    for brand, ratings in brand_ratings.items():
        avg_rating = sum(ratings) / len(ratings)
        results.append({
            'brand': brand,
            'average_rating': round(avg_rating, 2)
        })

    # Сортировка по убыванию рейтинга
    results.sort(key=lambda x: x['average_rating'], reverse=True)
    return results


def generate_report(results):
    """
    Генерирует красивый отчет в виде таблицы
    Объяснение:
    - Преобразуем данные в формат для tabulate
    - Используем 'grid' для красивого отображения
    """
    table_data = []
    for item in results:
        table_data.append([item['brand'], item['average_rating']])

    headers = ['Бренд', 'Средний рейтинг']
    return tabulate(table_data, headers=headers, tablefmt='grid')


def main():
    """
    Главная функция скрипта
    Объяснение последовательности:
    1. Парсим аргументы командной строки
    2. Читаем данные из файлов
    3. Вычисляем средние рейтинги
    4. Генерируем и выводим отчет
    """
    # Парсинг аргументов командной строки
    parser = argparse.ArgumentParser(description='Анализ рейтинга брендов')
    parser.add_argument(
        '--files', nargs='+', required=True, help='Пути к CSV файлам'
        )
    parser.add_argument('--report', required=True, help='Название отчета')

    args = parser.parse_args()

    # Проверяем, что запрашивается правильный отчет
    if args.report != 'average-rating':
        print("Ошибка: поддерживается только отчет 'average-rating'")
        return

    # Чтение и обработка данных
    brand_ratings = read_csv_files(args.files)

    if not brand_ratings:
        print("Нет данных для анализа")
        return

    # Расчет результатов
    results = calculate_average_ratings(brand_ratings)

    # Вывод отчета
    report = generate_report(results)
    print(report)


if __name__ == '__main__':
    main()
