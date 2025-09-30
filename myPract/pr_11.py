# with open("hello.txt", "w") as file:
#     file.write("Гав\n")
# class Dog:
#     def bark(self):
#         return "Гав"
#
# dog = Dog()
# sound = dog.bark()
#
# with open("hello.txt", "w") as file:
#     file.write(sound + "\n")

# def main():
    # filename = input("Введите путь к файлу: ")
    # if not os.path.exists(filename):
    #     print("Указанный файл не существует")
    # else:
    #     words = get_words(filename)
    #     words_dict = get_words_dict(words)
    #     print(f"Кол-во слов: {len(words)}")
    #     print(f"Кол-во уникальных слов: {len(words_dict)}")
    #     print("Все использованные слова:")
    #     for word in words_dict:
    #         print(word.ljust(20), words_dict[word])


# if __name__ == "__main__":
    # main()

# def get_words_dict(words):
#     words_dict = dict()
#
#     for word in words:
#         if word in words_dict:
#             words_dict[word] = words_dict[word] + 1
#         else:
#             words_dict[word] = 1
#     return words_dict

# class dog:
#     c=dog("собака")
#     print(c.gav(3))
#     def __init__(self,name = "собака"):
#         self.name = name
#
# def gav(self,)
#
#
# class Dog:
#     def __init__(self, name="собака"):
#         self.name = name
#
#     def gav(self, times=1):
#         myfile = open("hello.txt", "w")
#         for n in range(times):
#             myfile.write("Гав\n")
#
#
# c = Dog("Шарик")
#
# c.gav(3)
#

import pygame

pygame.init()
dis= pygame.display.set_mode((500,400))


dis_over=False
while not dis_over:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            print(event)
            pygame.quit()
    r=pygame.Rect(150,100,200,200)
    color=(255,0,0)
    pygame.draw.rect(dis,color,r,0)
    r = pygame.Rect(240, 120, 80, 80)
    color = (255,100,100)
    pygame.draw.rect(dis, color, r, 0)
    r = pygame.Rect(240, 220, 50, 80)
    color = (155, 30, 70)
    pygame.draw.rect(dis, color, r, 0)
    pygame.display.update()
quit()

