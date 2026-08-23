# task_1
"""default = "as 23 fdfdg544"
print(",".join(char for char in default if char.isdigit()))

st = input("Enter a string: ")
digits = [char for char in st if char.isdigit()]
print(",".join(digits))
if digits == []:
    print("No digits found.")"""

# task_2
"""st = "as 23 fdfdg544 34"
clean_st = "".join(char for char in st if char.isdigit() or char.isspace())
print(", ".join(clean_st.split()))"""

# task_3
"""greeting = "Hello, world"
print(", ".join([char.upper() for char in greeting]))"""

# task_4
"""print([num**2 for num in range(51) if num % 2 != 0])

my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print([num**2 for num in my_list if 0 <= num <= 50 and num % 2 != 0])"""


# function
"""def square_odds(numbers):
    print([num for num in numbers])


def find_max(num1, num2, num3):
    print(max(num1, num2, num3))
    return max(num1, num2, num3)


def find_min(*numbers):
    print(min(numbers))
    return min(numbers)


def find_max_list(number_list):
    return max(number_list)


def find_min_list(number_list):
    return min(number_list)


def find_sum_list(number_list):
    return sum(number_list)


def find_average_list(number_list):
    return sum(number_list) / len(number_list)"""

# task_5

"""my_list = [22, 3, 5, 2, 8, 2, -23, 8, 23, 5]
print(min(my_list))
unique_list = []
for num in my_list:
    if num not in unique_list:
        unique_list.append(num)
print("Без дублікатів:", unique_list)"""

"""replaced_list = my_list.copy()
for i in range(len(replaced_list)):
    if (i + 1) % 4 == 0:
        replaced_list[i] = "X"
print(replaced_list)"""


"""def draw_square(side):
    if side < 1:
        return
    for i in range(side):
        if i == 0 or i == side - 1:
            print("* " * side)
        else:
            print("* " + "  " * (side - 2) + "*")


draw_square(5)"""

"""row = 1
while row <= 10:
    col = 1
    while col <= 10:
        print(f"{row * col}\t", end="")
        col += 1
    print()
    row += 1"""


"""def run_menu():
    while True:
        print("\n--- ГОЛОВНЕ МЕНЮ ---")
        print("1 — Робота зі списком (мін, дублікати, 'X')")
        print("2 — Намалювати порожній квадрат")
        print("3 — Табличка множення (через while)")
        print("0 — Вийти з програми")

        choice = input("Обери пункт меню (0-3): ")

        if choice == "1":
            my_list = [22, 3, 5, 2, 8, 2, -23, 8, 23, 5]
            print("\nСписок:", my_list)
            print("1) Мін. число:", min(my_list))

            unq = []
            for n in my_list:
                if n not in unq:
                    unq.append(n)
            print("2) Без дублікатів:", unq)

            replaced = [
                val if (idx + 1) % 4 != 0 else "X" for idx, val in enumerate(my_list)
            ]
            print("3) Заміна кожної 4-ї позиції на X:", replaced)

        elif choice == "2":
            size = int(input("Введіть розмір сторони квадрата: "))
            draw_square(size)

        elif choice == "3":
            print("\nТаблиця множення:")
            row = 1
            while row <= 10:
                col = 1
                while col <= 10:
                    print(f"{row * col}\t", end="")
                    col += 1
                print()
                row += 1

        elif choice == "0":
            print("Бувай! Програму завершено.")
            break

        else:
            print("Невірний вибір! Спробуй ще раз.")


run_menu()"""
