from fastapi import FastAPI

app = FastAPI()

def square_num(numbers):
    squares = []
    for num in numbers:
        square = num ** 2
        squares.append(square)
    return sum(squares)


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


def smash(words):
    new_list = []
    for word in words:
        new_word = word.strip()
        new_list.append(new_word)
    new_str = " ".join(new_list)
    return new_str

def hello_five():
    return ["Hello world"] * 5


#вывод результатов функций через FastAPI на странице в браузере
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
