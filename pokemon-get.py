import requests

"""
Программа для работы с PokéAPI - базой данных покемонов.

Функциональность:
1. Получает список первых 20 покемонов через GET-запрос к endpoint /pokemon
2. Выводит имена всех полученных покемонов в виде нумерованного списка
3. Запрашивает у пользователя ввод названия покемона через input()
4. Отправляет GET-запрос для получения полной информации о выбранном покемоне
5. Извлекает и форматирует следующие данные:
   - Имя покемона
   - Тип(ы) покемона
   - Вес (в килограммах)
   - Рост (в метрах) 
   - Список способностей

Особенности работы:
- Использует официальное PokéAPI (https://pokeapi.co/)
- Автоматически конвертирует единицы измерения (API возвращает вес в гектограммах и рост в дециметрах)
- Обрабатывает покемонов с несколькими типами и способностями
- Выводит информацию в удобочитаемом формате

Пример использования:
1. Программа показывает список первых 20 покемонов
2. Пользователь вводит название (например: clefairy, pikachu, charizard)
3. Программа отображает детальную информацию о выбранном покемоне
"""

# Получаем список первых 20 покемонов
list_url = "https://pokeapi.co/api/v2/pokemon?limit=20"
response = requests.get(list_url)
pokemon_list = response.json()["results"]

# Выводим имена покемонов
print("Список первых 20 покемонов:")
for pokemon in pokemon_list:
    print(pokemon["name"])

# Получаем выбранного покемона
selected_name = input("\nВведите название покемона: ").strip().lower()
pokemon_url = f"https://pokeapi.co/api/v2/pokemon/{selected_name}"

try:
    pokemon_data = requests.get(pokemon_url).json()
except:
    print("Ошибка при получении данных о покемоне")
    exit()

# Извлекаем и выводим информацию
print(f"\nИнформация о {selected_name.capitalize()}:")
print(f"Имя: {pokemon_data['name'].capitalize()}")
print("Тип(ы):", ", ".join([t['type']['name'] for t in pokemon_data['types']]))
print(f"Вес: {pokemon_data['weight'] / 10} кг")
print(f"Рост: {pokemon_data['height'] / 10} м")
print("Способности:", ", ".join([a['ability']['name'] for a in pokemon_data['abilities']]))