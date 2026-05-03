## ------------- Question 1 ------------------- ##
def is_palindrome_sentence(sentence: str) -> bool:
    # TODO: Implement this function, return a boolean value
    sentence=sentence.strip().replace(' ','')
    b='' # reversed string
    for i in range(len(sentence)-1,-1,-1):
        b = b+sentence[i]
    #print(b)
    
    if sentence == b:
        return True
    else:
        return False

# This can also be done easily using [::-1] and compare with original string

#function check
#print(is_palindrome_sentence('al a'))



##------------- Question 2 ------------------- ##
def count_characters(s: str, a: str) -> int:
    # TODO: Implement this function, return an integer value
    # posibility of duplicates in a
    without_duplicate_a = ''
    for i in a:
        if i not in without_duplicate_a:
            without_duplicate_a = without_duplicate_a + i 
    total_count = 0

    for i in without_duplicate_a:
        total_count = total_count + s.count(i)
    
    return total_count
# function check
#print(count_characters('abandon','aeiouaa'))
#print(count_characters('My grandpa is 70 years old.','0123456789'))


##------------- Question 3 ------------------- ##
def remove_consecutive_duplicates(s: str) -> str:
    # TODO: Implement this function, return a string value
    cur_char = s[0] 
    final_string =''
    # check if the char equals to cur_char, if not we assing the cur_char to next character and add the prev one to final_string
    for i in range(1,len(s)):  
        if s[i] != cur_char:
            final_string = final_string + cur_char
            cur_char = s[i]
    final_string=final_string+cur_char

    return final_string

# function check
# print(remove_consecutive_duplicates('helloo wooorld'))
# print(remove_consecutive_duplicates('aabbcCddeee'))
# print(remove_consecutive_duplicates('aaabb@@@aaccd'))
