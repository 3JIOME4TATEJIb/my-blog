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

