# a = int(input("Сколько чисел хочешь ввести: "))
# sp = []
# s = 0
# for i in range(a):
#    num = int(input(f"{i+1})ваше число {i+1}:" ))
#    sp.append(num)
# print("командный код", sp)
# for l in range(len(sp)):
#     s +=sp[l]
# print("сумма",s)
print("summ бесконечный поток чисел:")
s = 0
i=1
while i !=0 :
    m=int(input("vvedi number:"))
    s +=m
    i += 1
    if m==0:
        break
print("сумма",s)

