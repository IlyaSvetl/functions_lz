def main():
    try:
        #  Ввод списка чисел через пробел
        user_input= input("Введите числа через пробел: ")
        
        # Преобразуем строку в список чисел (float)
        numbers= [float(x.replace(',', '.')) for x in user_input.split()]
        
        #  Вычисление суммы
        total= sum(numbers)
        
        # Вывод результата
        print(f"\nВведённый список: {numbers}")
        print(f"Сумма всех чисел: {total}")
        
    except ValueError:
        print("Ошибка: пожалуйста, введите только числа, разделённые пробелами.")

if __name__ == "__main__":
    main()