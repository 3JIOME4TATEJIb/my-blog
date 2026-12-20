from fastapi import FastAPI

app = FastAPI()

#проверка импорта функции square_num из папки solutions в main.py (они находятся на одном уровне)
#почему-то импортировались все функции, хотя я вызвал только square_num
from solutions.lists import square_num, remove_char

#Для запуска FastAPI:

#cd C:\Users\1\OneDrive\Документы\Programming
#venv\Scripts\python.exe -m fastapi dev main.py
#or
#перейти к папке файла (Programming)
#venv\Scripts\activate
#fastapi dev main.py


#Судя по приглашению PS C:\\Users\\1\\AppData\\Local\\Programs\\Microsoft VS Code>, 
#вы находитесь в папке установки самого VS Code. Там вашего проекта нет, поэтому PowerShell ищет модуль venv в системных папках и не находит его.
#
#Файл активации лежит в вашем проекте, а не там, 
#где установлен редактор. Нужно сначала перейти в папку 
#проекта:
#
#powershell
#cd C:\\путь\\к\\вашему\\проекту\\myapi
#(подставьте путь, где вы создавали папку myapi — например, cd C:\Users\1\Documents\myapi или cd ~\Desktop\myapi)

"""
from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def read_root():
    return {"message": "Hello, world!"}
"""

#как я понял отслеживает вызов и проверяет состояние запроса (никакого вывода на страницу браузера)

"""
@app.get('/items{item_id}')
def read_item(item_id: int):
    return {"item_id": item_id}

"""


#В терминал:
#
#fastapi dev main.py
#
#or
#
#uvicorn main:app --reload




#Откройте в браузере http://127.0.0.1:8000 — увидите ответ 
#в JSON. А на http://127.0.0.1:8000/docs вас ждёт 
#автодокументация Swagger UI, где все эндпоинты можно 
#тестировать прямо в браузере — это одна из киллер-фич 
#FastAPI.

###ЭТА КОМАНДА ЗАПУСТИЛАСЬ В ТЕРМИНАЛЕ: #fastapi -m dev main.py

##Теперь работает просто fastapi dev main.py 
#после этих строк в терминале (подряд):
#Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
#venv\Scripts\activate
#теперь путь выглядит так (с добавкой venv):
#(venv) PS C:\Users\1\OneDrive\Документы\Programming> 

#Дальше писать так:
#pip list (если fastapi и uvicorn нет, еще команда:
#pip install "fastapi[standard]")
#
#(venv) PS C:\Users\1\OneDrive\Документы\Programming> pip install "fastapi[standard]"

#Есть аналогичный вариант бех смены политики выполнения (без Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser и дальнейших команд);
#Выглядит он так: 
#venv\Scripts\python.exe -m fastapi dev main.py
#venv\Scripts\python.exe -m pip install "fastapi[standard]"

#выход: ctrl + C

"""
def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

print(square_num([1, 2, 2]))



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


def smash(words):
    new_list = []
    for word in words:
        new_word = word.strip()
        new_list.append(new_word)
    new_str = " ".join(new_list)
    return new_str

res = smash(['I', 'hate', 'myself'])
print(res)

"""


from fastapi import FastAPI 

app = FastAPI()

"""1 способ
@app.get("/hello")
def hello_five():
    return {"messages": ["Hello, world"] * 5}
"""

"""2 способ
@app.get("/print-hello")
def print_hello():
    for i in range(5):
        print("Hello world")
    return {"status": "готов, смотри консоль"}
"""

"""3 способ
@app.get("/hello/{n}")
def hello_n(n: int):
    return {"message": "Hello world", "number": n}
"""


"""
def add(a: int, b: int) -> int:
    return a + b

def square(n: int) -> int:
    return n ** 2

def five_hello() -> list[str]:
    return ["Hello world"] * 5

@app.get("/sum")
def get_sum(a: int = 2, b: int = 3):
    return {'result': add(a, b)}

@app.get("/square/{n}")
def get_square(n: int):
    return {"result": square(n)}

@app.get("/hello")
def get_hello():
    return {"messages": five_hello()}
"""

"""

Функции с аргументами из запроса. a: int = 2 — это query-параметры с значением по умолчанию. 
Откройте http://127.0.0.1:8000/sum?a=10&b=20 — получите {"result": 30}.
Функции с аргументом из пути. /square/{n} — значение берётся из URL: http://127.0.0.1:8000/square/7 → {"result": 49}.
Вызов функций без аргументов. /hello просто возвращает результат five_hello().
В docs можно посмотреть вид подробнее

"""

def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

#print(square_num([1, 2, 2]))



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
       
#print(remove_char('xuz')) 


def smash(words):
    new_list = []
    for word in words:
        new_word = word.strip()
        new_list.append(new_word)
    new_str = " ".join(new_list)
    return new_str

#res = smash(['I', 'hate', 'myself'])
#print(res)



#def add(a: int, b: int) -> int:
#    return a + b
#
#def square(n: int) -> int:
#    return n ** 2
#
#def five_hello() -> list[str]:
#    return ["Hello world"] * 5
#
#@app.get("/sum")
#def get_sum(a: int = 2, b: int = 3):
#    return {'result': add(a, b)}
#
#@app.get("/square/{n}")
#def get_square(n: int):
#    return {"result": square(n)}
#
#@app.get("/hello")
#def get_hello():
#    return {"messages": five_hello()}


def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)

@app.get("/square")
def get_square_num():
    return {"square result": square_num([1, 2, 3])}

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

@app.get('/remove')
def get_remove_char():
    return {"result of delition": remove_char('xuz')}


def smash(words):
    new_list = []
    for word in words:
        new_word = word.strip()
        new_list.append(new_word)
    new_str = " ".join(new_list)
    return new_str

@app.get('/smash')
def get_smash():
    return {"result": smash(['i', 'hate', 'myself'])}


#7 кю
#Фильтрация списка (использовал ИИ!!!)

##Зеленый (ничего удивительного...ИИ справился:))

def filter_list(seq):
    result = list(filter(lambda x: isinstance(x, (int)), seq))
    for elem in result:
        if elem < 0:
            result.remove(elem)
    dict_result = dict.fromkeys(result)
    origin_result = list(dict_result.keys())
    return origin_result

print(filter_list([1, 2, 3, 'sa', 'mhm', 20, 3.5, -4, 9, 3, 2, 1]))




