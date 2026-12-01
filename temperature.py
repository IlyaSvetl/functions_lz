def celsius_to_fahrenheit(celsius):
    """Переводит температуру из Цельсия в Фаренгейт"""
    return celsius * 9 / 5 + 32 #Формула перевода цельсиев в фаренгейты

def main():
    """Основная функция: запрашиваем данные ну и выводим результат"""
    try:
        # Просим ввести температуру и преобразовываем в вещественное число
        celsius_input = input("Введите температуру в градусах Цельсия: ")
        celsius = float(celsius_input)
        
        # Вызываем функцию перевода
        fahrenheit = celsius_to_fahrenheit(celsius)
        
        # Выводим результат
        print(f"{celsius}°C = {fahrenheit}°F")
        
    except ValueError:
        # Выведем ошибку если введем вместа числа буквы
        print("Ошибка: пожалуйста, введите корректное число.")

# Точка входа в программу
if __name__ == "__main__":
    main()