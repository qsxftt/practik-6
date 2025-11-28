import requests
import json

"""
Pokémon Team Manager - Менеджер команды покемонов

ОПИСАНИЕ ПРОГРАММЫ:
Эта программа представляет собой менеджер команды покемонов, который позволяет пользователям
создавать и управлять своей собственной командой покемонов. Программа использует PokeAPI
для получения актуальных данных о покемонах.

ОСНОВНЫЕ ВОЗМОЖНОСТИ:
1. Добавление покемонов в команду (с проверкой на дубликаты)
2. Удаление покемонов из команды
3. Просмотр всей команды с основной информацией
4. Поиск покемона по имени в команде
5. Просмотр детальной информации о конкретном покемоне
6. Проведение тренировочных боев между покемонами
7. Просмотр доступных покемонов из PokeAPI с постраничной навигацией
8. Сохранение и загрузка команды из JSON-файла

КАК РАБОТАЕТ ПРОГРАММА:
- Программа использует официальное PokeAPI (https://pokeapi.co/) для получения данных
- При добавлении покемона делается запрос к API для получения всей информации
- Данные о команде хранятся в памяти во время работы программы
- Для сохранения прогресса между сессиями используется JSON-файл
- Бои основаны на статистиках покемонов с элементом случайности

СТРУКТУРА ДАННЫХ ПОКЕМОНА:
Каждый покемон в команде содержит следующую информацию:
- name: имя покемона
- id: уникальный идентификатор
- types: список типов (огонь, вода, и т.д.)
- stats: характеристики (HP, атака, защита, и т.д.)
- abilities: список способностей
- height: рост
- weight: вес
- moves: первые 5 умений

ИНСТРУКЦИЯ ПО ИСПОЛЬЗОВАНИЮ:
1. Запустите программу
2. Выберите нужное действие из меню (1-10)
3. Для добавления покемона введите его имя (например: pikachu, charizard, bulbasaur)
4. Используйте функцию просмотра доступных покемонов, чтобы узнать какие покемоны существуют
5. Сохраняйте команду перед выходом для сохранения прогресса

ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ:
- Добавить покемона: введите "pikachu"
- Устроить бой: выберите двух покемонов из команды
- Просмотреть покемонов: используйте интерактивный режим для изучения
"""

class PokemonTeamManager:
    def __init__(self):
        self.team = []
        self.base_url = "https://pokeapi.co/api/v2/"
    
    def get_pokemon_data(self, name):
        """Получает данные покемона из PokeAPI"""
        try:
            response = requests.get(f"{self.base_url}pokemon/{name.lower()}")
            if response.status_code == 200:
                return response.json()
            else:
                print(f"Покемон '{name}' не найден!")
                return None
        except Exception as e:
            print(f"Ошибка при получении данных: {e}")
            return None
    
    def show_available_pokemons(self, limit=20, offset=0):
        """Показывает доступных покемонов из PokeAPI"""
        try:
            print(f"\n{'='*60}")
            print(f"ДОСТУПНЫЕ ПОКЕМОНЫ (показано {limit} из {offset+1}-{offset+limit}):")
            print(f"{'='*60}")
            
            response = requests.get(f"{self.base_url}pokemon?limit={limit}&offset={offset}")
            if response.status_code == 200:
                data = response.json()
                
                print("СПИСОК ПОКЕМОНОВ:")
                print("-" * 60)
                
                for i, pokemon in enumerate(data['results'], 1):
                    # Получаем дополнительную информацию для каждого покемона
                    pokemon_data = self.get_pokemon_data(pokemon['name'])
                    if pokemon_data:
                        types = [t['type']['name'] for t in pokemon_data['types']]
                        print(f"{i + offset}. {pokemon['name'].title()} (ID: {pokemon_data['id']})")
                        print(f"   Типы: {', '.join(t.title() for t in types)}")
                        print(f"   URL: {pokemon['url']}")
                        print("-" * 40)
                    else:
                        print(f"{i + offset}. {pokemon['name'].title()} - не удалось загрузить данные")
                        print("-" * 40)
                
                # Показываем навигацию
                print(f"\nВсего покемонов в API: {data['count']}")
                if offset > 0:
                    print("← Предыдущая страница: 11")
                if offset + limit < data['count']:
                    print("Следующая страница: 12")
                
                return True
            else:
                print("Ошибка при получении списка покемонов!")
                return False
                
        except Exception as e:
            print(f"Ошибка: {e}")
            return False
    
    def browse_pokemons_interactive(self):
        """Интерактивный просмотр покемонов с постраничной навигацией"""
        offset = 0
        limit = 20
        
        while True:
            self.show_available_pokemons(limit, offset)
            
            print(f"\n{'='*40}")
            print("НАВИГАЦИЯ:")
            print("1. Добавить покемона в команду")
            if offset > 0:
                print("11. Предыдущая страница")
            if offset + limit < 2000:  
                print("12. Следующая страница")
            print("0. Вернуться в главное меню")
            print(f"{'='*40}")
            
            choice = input("Выберите действие: ").strip()
            
            if choice == '0':
                break
            elif choice == '1':
                name = input("Введите имя покемона для добавления: ").strip()
                self.add_pokemon(name)
            elif choice == '11' and offset > 0:
                offset -= limit
            elif choice == '12':
                offset += limit
            else:
                print("Неверный выбор!")
    
    def add_pokemon(self, name):
        """Добавляет покемона в команду"""
        # Проверяем, есть ли уже покемон в команде
        if any(pokemon['name'] == name.lower() for pokemon in self.team):
            print(f"Покемон '{name}' уже есть в команде!")
            return False
        
        # Получаем данные покемона
        pokemon_data = self.get_pokemon_data(name)
        if pokemon_data:
            pokemon_info = {
                'name': pokemon_data['name'],
                'id': pokemon_data['id'],
                'types': [t['type']['name'] for t in pokemon_data['types']],
                'stats': {stat['stat']['name']: stat['base_stat'] for stat in pokemon_data['stats']},
                'abilities': [ability['ability']['name'] for ability in pokemon_data['abilities']],
                'height': pokemon_data['height'],
                'weight': pokemon_data['weight'],
                'moves': [move['move']['name'] for move in pokemon_data['moves'][:5]] 
            }
            self.team.append(pokemon_info)
            print(f"Покемон '{name}' успешно добавлен в команду!")
            return True
        return False
    
    def remove_pokemon(self, name):
        """Удаляет покемона из команды"""
        name = name.lower()
        for i, pokemon in enumerate(self.team):
            if pokemon['name'] == name:
                del self.team[i]
                print(f"Покемон '{name}' удален из команды!")
                return True
        print(f"Покемон '{name}' не найден в команде!")
        return False
    
    def view_team(self):
        """Показывает всех покемонов в команде"""
        if not self.team:
            print("Команда пуста!")
            return
        
        print(f"\n{'='*50}")
        print("ВАША КОМАНДА ПОКЕМОНОВ:")
        print(f"{'='*50}")
        
        for i, pokemon in enumerate(self.team, 1):
            print(f"{i}. {pokemon['name'].title()} (ID: {pokemon['id']})")
            print(f"   Типы: {', '.join(t.title() for t in pokemon['types'])}")
            print(f"   HP: {pokemon['stats']['hp']} | Атака: {pokemon['stats']['attack']} | Защита: {pokemon['stats']['defense']}")
            print(f"   Способности: {', '.join(a.title() for a in pokemon['abilities'][:3])}")
            print("-" * 50)
    
    def view_pokemon_details(self, name):
        """Показывает подробную информацию о покемоне"""
        name = name.lower()
        for pokemon in self.team:
            if pokemon['name'] == name:
                print(f"\n{'='*60}")
                print(f"ДЕТАЛЬНАЯ ИНФОРМАЦИЯ О {pokemon['name'].upper()}:")
                print(f"{'='*60}")
                print(f"ID: {pokemon['id']}")
                print(f"Типы: {', '.join(t.title() for t in pokemon['types'])}")
                print(f"Рост: {pokemon['height'] / 10} м")
                print(f"Вес: {pokemon['weight'] / 10} кг")
                
                print("\nХАРАКТЕРИСТИКИ:")
                for stat, value in pokemon['stats'].items():
                    print(f"  {stat.title()}: {value}")
                
                print(f"\nСПОСОБНОСТИ:")
                for ability in pokemon['abilities']:
                    print(f"  {ability.title()}")
                
                print(f"\nПЕРВЫЕ 5 УМЕНИЙ:")
                for move in pokemon['moves']:
                    print(f"  {move.title()}")
                
                return True
        
        print(f"Покемон '{name}' не найден в команде!")
        return False
    
    def find_pokemon(self, name):
        """Находит покемона по имени в команде"""
        name = name.lower()
        for pokemon in self.team:
            if pokemon['name'] == name:
                print(f"\nПокемон '{name.title()}' найден в команде!")
                return True
        print(f"Покемон '{name}' не найден в команде!")
        return False
    
    def training_battle(self, pokemon1_name, pokemon2_name):
        """Проводит тренировочный бой между двумя покемонами"""
        pokemon1 = None
        pokemon2 = None
        
        # Ищем покемонов в команде
        for pokemon in self.team:
            if pokemon['name'] == pokemon1_name.lower():
                pokemon1 = pokemon
            if pokemon['name'] == pokemon2_name.lower():
                pokemon2 = pokemon
        
        if not pokemon1:
            print(f"Покемон '{pokemon1_name}' не найден в команде!")
            return
        if not pokemon2:
            print(f"Покемон '{pokemon2_name}' не найден в команде!")
            return
        
        print(f"\n{'='*40}")
        print("ТРЕНИРОВОЧНЫЙ БОЙ!")
        print(f"{'='*40}")
        print(f"{pokemon1['name'].title()} vs {pokemon2['name'].title()}")
        print(f"{'='*40}")
        
        # Простая логика боя на основе характеристик
        p1_score = (
            pokemon1['stats']['hp'] + 
            pokemon1['stats']['attack'] + 
            pokemon1['stats']['defense']
        )
        
        p2_score = (
            pokemon2['stats']['hp'] + 
            pokemon2['stats']['attack'] + 
            pokemon2['stats']['defense']
        )
        
        # Добавляем случайный элемент для интереса
        import random
        p1_score += random.randint(1, 20)
        p2_score += random.randint(1, 20)
        
        print(f"\nСИЛЫ ПОКЕМОНОВ:")
        print(f"{pokemon1['name'].title()}: {p1_score}")
        print(f"{pokemon2['name'].title()}: {p2_score}")
        
        if p1_score > p2_score:
            winner = pokemon1['name'].title()
            loser = pokemon2['name'].title()
        elif p2_score > p1_score:
            winner = pokemon2['name'].title()
            loser = pokemon1['name'].title()
        else:
            print("\nНИЧЬЯ! Оба покемона сражались достойно!")
            return
        
        print(f"\n🏆 ПОБЕДИТЕЛЬ: {winner}!")
        print(f"💥 {winner} побеждает {loser} в напряженной битве!")
    
    def save_team(self, filename="pokemon_team.json"):
        """Сохраняет команду в файл"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(self.team, f, ensure_ascii=False, indent=2)
            print(f"Команда сохранена в файл '{filename}'!")
        except Exception as e:
            print(f"Ошибка при сохранении: {e}")
    
    def load_team(self, filename="pokemon_team.json"):
        """Загружает команду из файла"""
        try:
            with open(filename, 'r', encoding='utf-8') as f:
                self.team = json.load(f)
            print(f"Команда загружена из файла '{filename}'!")
        except FileNotFoundError:
            print(f"Файл '{filename}' не найден!")
        except Exception as e:
            print(f"Ошибка при загрузке: {e}")

def main():
    manager = PokemonTeamManager()
    
    while True:
        print(f"\n{'='*50}")
        print("МЕНЕДЖЕР КОМАНДЫ POKEMON")
        print(f"{'='*50}")
        print("1. Добавить покемона в команду")
        print("2. Удалить покемона из команды")
        print("3. Просмотреть всю команду")
        print("4. Найти покемона по имени")
        print("5. Показать детальную информацию о покемоне")
        print("6. Тренировочный бой")
        print("7. Просмотреть доступных покемонов")
        print("8. Сохранить команду")
        print("9. Загрузить команду")
        print("10. Выйти")
        print(f"{'='*50}")
        
        choice = input("Выберите действие (1-10): ").strip()
        
        if choice == '1':
            name = input("Введите имя покемона: ").strip()
            manager.add_pokemon(name)
        
        elif choice == '2':
            name = input("Введите имя покемона для удаления: ").strip()
            manager.remove_pokemon(name)
        
        elif choice == '3':
            manager.view_team()
        
        elif choice == '4':
            name = input("Введите имя покемона для поиска: ").strip()
            manager.find_pokemon(name)
        
        elif choice == '5':
            name = input("Введите имя покемона для детальной информации: ").strip()
            manager.view_pokemon_details(name)
        
        elif choice == '6':
            if len(manager.team) < 2:
                print("Нужно как минимум 2 покемона для боя!")
            else:
                manager.view_team()
                pokemon1 = input("Введите имя первого покемона: ").strip()
                pokemon2 = input("Введите имя второго покемона: ").strip()
                manager.training_battle(pokemon1, pokemon2)
        
        elif choice == '7':
            print("\nПРОСМОТР ДОСТУПНЫХ ПОКЕМОНОВ:")
            print("1. Быстрый просмотр (первые 20)")
            print("2. Интерактивный просмотр с навигацией")
            sub_choice = input("Выберите вариант (1-2): ").strip()
            
            if sub_choice == '1':
                limit = input("Сколько покемонов показать (по умолчанию 20): ").strip()
                limit = int(limit) if limit.isdigit() else 20
                manager.show_available_pokemons(limit=limit)
            elif sub_choice == '2':
                manager.browse_pokemons_interactive()
            else:
                print("Неверный выбор!")
        
        elif choice == '8':
            filename = input("Введите имя файла для сохранения (по умолчанию: pokemon_team.json): ").strip()
            if not filename:
                filename = "pokemon_team.json"
            manager.save_team(filename)
        
        elif choice == '9':
            filename = input("Введите имя файла для загрузки (по умолчанию: pokemon_team.json): ").strip()
            if not filename:
                filename = "pokemon_team.json"
            manager.load_team(filename)
        
        elif choice == '10':
            print("До свидания! Счастливых приключений с Pokemon!")
            break
        
        else:
            print("Неверный выбор! Пожалуйста, выберите от 1 до 10.")

if __name__ == "__main__":
    main()