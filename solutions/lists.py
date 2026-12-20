"""
    Задачи со списками + вывод результата в браузер через FastAPI

#запуск через FastAPI в браузере:
#перейти к папке файла (путь)
#venv/Scripts/activate
#fastapi dev solutions/lists.py


#создание локального репозитория (на ПК) для app.py и коммит после скачивания Git
#!!!Обязательно писать!!!
#перейти в папку для создания репозитория (с кодом)
#git config --global user.name "Dmitry"
#git config --global user.email "dmitriy.kanaev.00@mail.ru"
#git init
#git status 
#git add app.py
#git commit -m "Сообщение о коммите"
"""

#-------------------1-----------------
#Task: 8 kyu Square(n) Sum
#Завершите функцию суммы квадратов так, чтобы она 
#возводила в квадрат каждое переданное в нее число, 
#а затем суммировала результаты вместе.
#Например, для [1, 2, 2] должно вернуться 9 потому что 
#1^2 + 2^2 + 2^2 = 9.

from fastapi import FastAPI

app = FastAPI()


#My solution is:
def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

print(square_num([1, 2, 2]))

@app.get('/square')
def get_square_num():
    return {"square result": square_num([1, 2, 2])}

#------------------2--------------------
"""
8 kyu
Remove First and Last Character
"""
def remove_char(s):
    if len(s) == 2:
        s = ''
        return s
    elif len(s) < 2:
        return
    else:
        letters = list(s)
        del letters[0]
        del letters[-1]
        new_word = ''
        for letter in letters:
            new_word += letter
        return new_word

            
print(remove_char('xuz'))    

@app.get('/remove')
def get_remove_char():
    return {"result of deletion": remove_char('xuz')}



