input_string = input()

def main(input: str):
    arr_input = input.split()
    if len(arr_input) != 3:
        raise Exception("Формат математической операции не удовлетворяет валидации - два операнда и один оператор")
    if '\n' in input:
        raise Exception("Число или арифметическая операция передается с новой строки")

    try:
        num_a = int(arr_input[0])
        num_b = int(arr_input[2])
    except:
        raise Exception("Операнд или операнды не являются числом или целым числом")

    if (num_a > 10 or num_a < 1) or (num_b > 10 or num_b < 1):
        raise Exception("Формат математической операции не валиден, операнд или операнды больше 10 или меньше 1")

    if arr_input[1] == '+':
        result = num_a + num_b
    elif arr_input[1] == '-':
        result = num_a - num_b
    elif arr_input[1] == '*':
        result = num_a * num_b
    elif arr_input[1] == '/':
        result = num_a // num_b
    else:
        raise Exception("Формат математической операции не валиден, такого оператора нет")

    print(result)


main(input_string)