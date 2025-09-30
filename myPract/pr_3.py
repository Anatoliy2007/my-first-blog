# def say_hello(): print("Hello")
#
#
# def say_goodbye(): print("Good Bye")
#
#
# message = say_hello
# message()
# message = say_goodbye
# message()

# message = say_hello

# def sum(a, b): return a + b
#
#
# def multiply(a, b): return a * b
#
#
# operation = sum
# result = operation(5, 6)
# print(result)
#
# operation = multiply
# print(operation(5, 6))

# def do_operation(a, b, operation):
#     result = operation(a, b)
#     print(f"result = {result}")
#
#
# def sum(a, b): return a + b
#
#
# def multiply(a, b): return a * b
#
#
# do_operation(5, 4, sum)  # result = 9
# do_operation(5, 4, multiply)  # result = 20

# def sum(a, b): return a + b
#
#
# def subtract(a, b): return a - b
#
#
# def multiply(a, b): return a * b
#
#
# def select_operation(choice):
#     if choice == 1:
#         return sum
#     elif choice == 2:
#         return subtract
#     else:
#         return multiply
# #

# operation = select_operation(1)  # operation = sum
# print(operation(10, 6))  # 16
#
# operation = select_operation(2)  # operation = subtract
# print(operation(10, 6))  # 4
#
# operation = select_operation(3)  # operation = multiply
# print(operation(10, 6))  # 60
#
# message = lambda: print("hello")
#
# message()
#
# def message():
#     print("hello")
#
#
# square = lambda n: n * n
#
# print(square(4))  # 16
# print(square(5))  # 25

# sum = lambda a, b: a + b
# print(sum(5, 6))
#
# def do_operation(a, b, operation):
#     result = operation(a, b)
#     print(f"result = {result}")
#
#
# do_operation(5, 4, lambda a, b: a + b)  # result = 9
# # do_operation(5, 4, lambda a, b: a * b)  # result = 20

# def select_operation(choice):
#     if choice == 1:
#         return lambda a, b: a + b
#     elif choice == 2:
#         return lambda a, b: a - b
#     else:
#         return lambda a, b: a * b
#
# #
# operation = select_operation(1)  # operation = sum
# print(operation(10, 6))  # 16
#
# operation = select_operation(2)  # operation = subtract
# print(operation(10, 6))  # 4
#
# operation = select_operation(3)  # operation = multiply
# print(operation(10, 6))  # 60

# a = 2       # число int
# b = 2.5     # число float
# c = a + b
# print(c)    # 4.5

# a = "2"
# b = 3
# c = int(a) + b
# print(c)    # 5
#
# a = int(15)     # a = 15
# b = int(3.7)    # b = 3
# c = int("4")    # c = 4
# e = int(False)    # e = 0
# f = int(True)     # f = 1

# a = "2.7"
# b = 3
# c = float(a) + b
# print(c) # 5.7

# a = float(15)
# b = float(3.7)
# c = float("4.7")
# d = float("5")
# e = float(False)
# f = float(True)
#
# a = str(False)      # a = "False"
# b = str(True)       # b = "True"
# c = str(5)         # c = "5"
# d = str(5.7)       # d = "5.7"

# age = 22
# message = "Age: " + str(age)   # Age: 22
# print(message)

# name = "Tom"
#
#
# def say_hi():
#     print("Hello", name)
#
#
# def say_bye():
#     print("Good bye", name)
#
#
# say_hi()
# say_bye()

# def say_hi():
#     name = "Sam"
#     surname = "Johnson"
#     print("Hello", name, surname)
#
#
# def say_bye():
#     name = "Tom"
#     print("Good bye", name)
#
#
# say_hi()
# say_bye()

# name = "Tom"
#
#
# def say_hi():
#     name = "Bob"  # скрываем значение глобальной переменной
#     print("Hello", name)
#
#
# def say_bye():
#     print("Good bye", name)
#
#
# say_hi()  # Hello Bob
# say_bye()  # Good bye Tom
#

