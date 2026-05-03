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

def is_legal_datetime(date_time: str) -> bool:
    """
    Checks if the given date-time string follows the correct format 'yyyy/mm/dd hh:mm - yyyy/mm/dd hh:mm'.
    
    Returns:
        True if the format is correct and the end time is after the start time.
        False otherwise.
    """
    date_time= date_time.lower()

    # getting info
    numbers = re.findall(r'(\d+)/(\d+)/(\d+) (\d+):(\d+)',date_time)

    int_numbers = []
    answer = True 
    #print(numbers)
    for i in numbers:
        if len(i[0]) != 4 or len(i[1]) != 2 or int(i[1])>12 or len(i[2]) !=2 or len(i[3]) !=2 or len(i[4]) !=2:
            answer = False
            break
        if i[1] == '02' and int(i[2])>28:
            answer = False
        if int(i[3]) >= 24 or int(i[4]) >= 60:
            answer = False
        int_numbers.append(tuple(map(int,i)))
    
    #print(int_numbers)

    if len(int_numbers)>1:
        if (int_numbers[1] <= int_numbers[0]) or (len(int_numbers)>2): # checking if the end time is max
            answer = False
        
    if len(numbers)==0:
        answer=False
    for i in numbers:
        if (int(i[0]) % 4 == 0 and (int(i[0]) % 100 != 0 or int(i[0]) % 400 == 0)) and (i[1] == '02' and int(i[2])>28): # leap year
            answer=True
        # else:
        #     answer=False


    return answer

#print(is_legal_datetime('1999/12/27 23:00 - 1999/12/28 23:59'))


def distill_log(log_file_path: str) -> Dict[int, dict]:
    a = ''

    with open(log_file_path,'r') as f:
        for i in f:
            a=a+i

    b=a
    a=a.lower()

    session_value = re.findall(r'\[session (\d+)\]',a)
    response_code = re.findall(r'\: (\d{3})\ ', a)
    sub = re.findall(r'Subject: (.*)',b)
    ip = re.findall(r'\[([0-9\.]+)\]', a)
    frm = re.findall(r'mail from:<([^>]+)>',a)
    to = re.findall(r'rcpt to:<([^>]+)>',a)

    session_value = list(set(session_value))

    outer_dict={}

    # to check ultiple sessions
    for i in session_value:
        s_string = '\n'.join(re.findall(rf'.*\[session {i}\].*', a))
        s_full = '\n'.join(re.findall(rf'.*\[Session {i}\].*', b))
        
        response_code = re.findall(r'\: (\d{3})\ ', s_string)
        sub = re.findall(r'Subject: (.*)', s_full)
        ip = re.findall(r'hello \[([0-9\.]+)\]', s_string)
        frm = re.findall(r'mail from:<([^>]+)>', s_string)
        to = re.findall(r'rcpt to:<([^>]+)>', s_string)

        inner_dict = {}

        if len(response_code) > 0:
            inner_dict['status'] = response_code[-1]
        else:
            inner_dict['status'] = None

        if len(frm) > 0:
            inner_dict['from'] = frm[0]
        else:
            inner_dict['from'] = None

        if len(to) > 0:
            inner_dict['to'] = to[0]
        else:
            inner_dict['to'] = None

        if len(sub) > 0:
            inner_dict['subject'] = sub[0].rstrip()
        else:
            inner_dict['subject'] = None

        if len(ip) > 0:
            inner_dict['client_ip'] = ip[0]
        else:
            inner_dict['client_ip'] = None

        outer_dict[i] = inner_dict

    return outer_dict


def detect_junk_emails(smtp_data: dict, trusted_ips: List[str]) -> List[int]:
    session_values = []
    for  i in smtp_data.keys():
        session_values.append(i)
    a = ''
    for i in smtp_data.values():

        a = a + str(i)
    
    ip_values=[]

    ip = re.findall(r"'([0-9\.]+)'", a)

    for i in ip:
        if '.' in i:
            ip_values.append(i)
        
    answer = []

    for i in ip_values:
        if i not in trusted_ips:
            answer.append(int(session_values[ip_values.index(i)]))

    return answer
