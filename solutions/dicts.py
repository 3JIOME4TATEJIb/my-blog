#7 кю
#Фильтрация списка (использовал ИИ!!!)

##Зеленый (ничего удивительного...ИИ справился:))

"""

В этом ката вы создадите функцию, которая принимает список неотрицательных целых чисел и 
строк и возвращает новый список с отфильтрованными строками.

"""

def filter_list(seq):
    result = list(filter(lambda x: isinstance(x, (int)), seq))
    for elem in result:
        if elem < 0:
            result.remove(elem)
    dict_result = dict.fromkeys(result)
    origin_result = list(dict_result.keys())
    return origin_result

