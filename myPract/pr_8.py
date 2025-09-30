import random
from sqlalchemy.sql.functions import random
from typer.rich_utils import negative_highlighter

a = int(input("Сколько чисел хочешь ввести: "))
sp = []
for i in range(a):
    num = random.randint(-100, 1000)
    sp.append((num))
    print(f"сгенирируй число")

print("Список:", sp)
print("Сумма:", sum(sp))
print("средне арифмитическое:", sum(sp) / len(sp))
print("максимальное:", max(sp))
print("минимальное", min(sp))
negatives = [x for x in sp if x <0]
print("отрицательные числа:", negatives if negatives else "нет отрицательнрых чисел")
print("задом наперед:", sp[::-1])

