from fastapi import FastAPI

app = FastAPI()

#проверка импорта функций square_num из папки solutions в main.py 
from solutions.lists import square_num, remove_char
from solutions.strings import smash
from solutions.dicts import filter_list

#тестирование результатов выполнения функций
if __name__ == "__main__":
    print(square_num([1, 2, 2]))
    print(remove_char('xuz'))
    print(smash(['I', 'hate', 'myself']))
    print(filter_list([1, 2, 3, 'sa', 'mhm', 20, 3.5, -4, 9, 3, 2, 1]))


@app.get("/lists/square")
def get_square_num():
    result = square_num([1, 2, 3])
    return {"square result": result}


@app.get('/lists/remove')
def get_remove_char():
    result = remove_char('xuz')
    return {"result of delition": result}


@app.get('/strings/smash')
def get_smash():
    result = smash(['i', 'hate', 'myself'])
    return {"result": result}


@app.get('/dicts/filter')
def get_filter_list():
    result = filter_list([1, 2, 3, 'sa', 'mhm', 20, 3.5, -4, 9, 3, 2, 1])
    return {"result of list filtering": result}

#запуск в браузере: путь из терминала/docs