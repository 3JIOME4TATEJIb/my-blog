"""
    Задачи со строками + вывод результата в браузер через FastAPI

#запуск:
#перейти к папке файла (путь)
#venv/Scripts/activate
#fastapi dev solutions/strings.py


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

from fastapi import FastAPI
app = FastAPI()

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

@app.get('/smash')
def get_smash():
    return {"result": smash(['I', 'hate', 'myself'])}