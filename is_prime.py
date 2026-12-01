import math


def is_prime(n):
    """Функция проверки числа на простоту."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    # Проверяем делители только до корня из n, с шагом 2 (только нечётные)
    for i in range(3, int(math.sqrt(n)) + 1, 2):
        if n % i == 0:
            return False
    return True


def main():
    try:
        user_input= input("Введите целое число: ")
        number= int(user_input)

        
        if is_prime(number):
            print(f"\nЧисло {number} является простым.")
            
        else:
            print(f"\nЧисло {number} НЕ является простым.")

            
    except ValueError:
        print("Ошибка: пожалуйста, введите целое число.") 


if __name__ == "__main__":
    main()