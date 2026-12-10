#наброски

"""
def smash(words):
    seq = ''
    for element in words:
        seq += element + ' '
    return seq

print(smash(['dima', 'lose', 'life']))
"""

#1 условие: множество слов должно разделяться пробелом при вводе
#2 условие: на пустую последовательность должна выводиться пустая строка
#3 условие: на одно слово должно выводиться слово

"""
words = input("Enter some words: ").strip()
ch_words = words.split(' ')
print(ch_words)
new_str = ''
for word in ch_words:
    word += ' '
    new_str += word
print(new_str)
"""


#ЗАЕБИСЬ НО
"""
def smash(words):
    #если вводится строка
    ch_words = words.split()
    new_str = ''
    for word in ch_words:
        word += ' '
        new_str += word
    return new_str

res = smash(input("Enter some words with space: ").strip())
print(res)

"""

#Финальная версия: зеленый

def smash(words):
    new_list = []
    for word in words:
        new_word = word.strip()
        new_list.append(new_word)
    new_str = " ".join(new_list)
    return new_str

res = smash(['I', 'hate', 'myself'])
print(res)