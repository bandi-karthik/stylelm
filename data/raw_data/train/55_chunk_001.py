from typing import List, Dict
import re


def is_valid_variable(name: str) -> bool:

    name = name.lower()
    # getting the numbers ,, alpha and special charsacters
    special_char = re.findall('[-,@,_]',name)
    numbers = re.findall('[0-9]',name)
    alphabets = re.findall('[a-z]',name)

    answer = True 
    for i in special_char:
        if name.index(i) not in [0,len(name)-1]:
            answer=True

    # maintaining order alpha are always front and numbers are last
    if len(numbers)>0 and len(alphabets)>0:
        for i in alphabets:
            if name.index(i) >= name.find(numbers[0]):
                answer = False
        for i in numbers:
            if name.index(i) < name.find(numbers[0]):
                answer = False

    if len(special_char) > 0:
        for i in special_char:
            if name.index(i) >= (len(name) - len(numbers)):
                answer = False

        # if first is special character then False
        if name[0] in special_char:
            answer = False


    if name[len(name)-1] in special_char or name[0] in special_char:
        answer=False

   
    return answer

#print(is_valid_variable('a@b@c@d000'))
