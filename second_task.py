
"""

1 вариант

def remove_char(s):
    s = input("Enter word: ")
    if len(s) <= 2:
        s = ''
    else:
        letters = list(s)
        del letters[0]
        del letters[-1]
        new_word = ''
        for letter in letters:
            new_word += letter
        return new_word

            
print(remove_char(s))    


        
    
#s = 'sanny'
#letters= list(s)
#
#del letters[0] 
#del letters[-1]
#print(letters)
#
#new_word = ''
#for letter in letters:
#    new_word += letter
#
#print(new_word)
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