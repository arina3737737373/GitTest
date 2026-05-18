import math

def run_calculator():
    while True:
        print("\n" + "="*40)
        print("Добро пожаловать в улучшенный калькулятор!")
        print("Доступные операции:")
        print("+ : сложение")
        print("- : вычитание")
        print("* : умножение")
        print("/ : деление")
        print("^ : возведение в степень")
        print("sqrt : квадратный корень (требует одно число)")
        print("% : процент от числа (например: 10% от 200)")
        print("fact : факториал числа (требует одно целое неотрицательное число)")
        print("square : квадрат числа")
        print("cube : куб числа")
        print("\nНажмите Enter без ввода операции, чтобы выйти")
        
        operation = input("Введите операцию (+, -, *, /, ^, sqrt, %, fact, square, cube): ").strip()
        
        if operation == "" or operation.lower() == "exit":
            print("Выход из калькулятора. До свидания!")
            break
        
        if operation in ["sqrt", "fact", "square", "cube"]:
            try:
                num = float(input("Введите число: "))
            except ValueError:
                print("Ошибка: введите корректное число!")
                continue
            
            if operation == "sqrt":
                if num >= 0:
                    result = math.sqrt(num)
                    print(f"√{num} = {result}")
                else:
                    print("Ошибка: квадратный корень из отрицательного числа!")
            
            elif operation == "fact":
                if num < 0 or num != int(num):
                    print("Ошибка: факториал определён только для целых неотрицательных чисел!")
                else:
                    result = math.factorial(int(num))
                    print(f"{int(num)}! = {result}")
            
            elif operation == "square":
                result = num ** 2
                print(f"{num}² = {result}")
            
            elif operation == "cube":
                result = num ** 3
                print(f"{num}³ = {result}")
        
        else:
            try:
                num1 = float(input("Введите первое число: "))
            except ValueError:
                print("Ошибка: введите корректное число!")
                continue
            
            if operation in ["+", "-", "*", "/", "^", "%"]:
                try:
                    num2 = float(input("Введите второе число: "))
                except ValueError:
                    print("Ошибка: введите корректное число!")
                    continue
                
                if operation == "+":
                    result = num1 + num2
                    print(f"{num1} + {num2} = {result}")
                
                elif operation == "-":
                    result = num1 - num2
                    print(f"{num1} - {num2} = {result}")
                
                elif operation == "*":
                    result = num1 * num2
                    print(f"{num1} * {num2} = {result}")
                
                elif operation == "/":
                    if num2 != 0:
                        result = num1 / num2
                        print(f"{num1} / {num2} = {result}")
                    else:
                        print("Ошибка: деление на ноль!")
                
                elif operation == "^":
                    result = num1 ** num2
                    print(f"{num1} ^ {num2} = {result}")
                
                elif operation == "%":
                    result = (num1 * num2) / 100
                    print(f"{num1}% от {num2} = {result}")
            
            else:
                print("Неверная операция!")

if __name__ == "__main__":
    run_calculator()
    input()
