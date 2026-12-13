#РЕЗУЛЬТАТЫ ВЫПОЛНЕНИЯ ФУНКЦИЙ + 5 СТРОК 'Hello World' через FastAPI 
#вызов фреймворка
from fastapi import FastAPI

app = FastAPI()

#-------------------1-----------------
#Task: 8 kyu Square(n) Sum
#Завершите функцию суммы квадратов так, чтобы она 
#возводила в квадрат каждое переданное в нее число, 
#а затем суммировала результаты вместе.
#Например, для [1, 2, 2] должно вернуться 9 потому что 
#1^2 + 2^2 + 2^2 = 9.

#My solution is:
def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

print(square_num([1, 2, 2]))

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

#-------------------3----------------
def smash(words):
    new_list = []
    for word in words:
        new_word = word.strip()
        new_list.append(new_word)
    new_str = " ".join(new_list)
    return new_str

res = smash(['I', 'hate', 'myself'])
print(res)


def hello_five():
    return ["Hello world"] * 5
print(hello_five())

#вывод результатов функций через фреймворк
@app.get('/square')
def get_square_num():
    return {"square result": square_num([1, 2, 2])}

@app.get('/remove')
def get_remove_char():
    return {"result of deletion": remove_char('xuz')}
@app.get('/smash')
def get_smash():
    return {'result': smash(['I', 'hate', 'myself'])}

@app.get('/hello')
def get_hello_five():
    return {"messages": hello_five()}

#запуск:
#перейти к папке файла (путь)
#venv/Scripts/activate
#fastapi dev app.py



