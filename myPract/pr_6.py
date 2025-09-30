# a = int(input("Введите первое число: "))
# b = int(input("Введите второе число: "))
# c = int(input("Введите третье число: "))
#
# max_num = max(a, b, c)
#
# print("Максимальное число:", max_num)
#
# pwd = input("Задайте пароль: ")
#
# if input("Введите пароль: ") == pwd:
#     nums = [int(input("Число: ")) for _ in range(3)]
#     print("Максимум:", max(nums))
# else:
#     print("Неверный пароль!")
#
# number=int(input("введите число-"))
# for i in range(1,100):
#     print(f"{number}*{i}={number*i}")

# number=int(input("введите число-"))
# for i in range(1,7):
#     print(f"{number}+{i}={number+i}")

# import random
#
# secret = random.randint(1, 5)
#
# print("Я загадал число от 1 до 5. Попробуй угадать!")
#
# while True:
#     guess = int(input("Твоё число:"))
#
#     if guess == secret:
#         print("Поздравляю! Ты угадал ")
#         break
#     elif guess < secret:
#         print("Моё число больше.")
#     else:
#         print("Моё число меньше.")