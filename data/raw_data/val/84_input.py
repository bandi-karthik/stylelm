from typing import List, Dict
import re

def is_valid_variable(name: str) -> bool:
    name = name.lower()
    special_char = re.findall('[-,@,_]', name)
    numbers = re.findall('[0-9]', name)
    alphabets = re.findall('[a-z]', name)
    answer = True
    for i in special_char:
        if name.index(i) not in [0, len(name) - 1]:
            answer = True
    if len(numbers) > 0 and len(alphabets) > 0:
        for i in alphabets:
            if name.index(i) >= name.find(numbers[0]):
                answer = False
        for i in numbers:
            if name.index(i) < name.find(numbers[0]):
                answer = False
    if len(special_char) > 0:
        for i in special_char:
            if name.index(i) >= len(name) - len(numbers):
                answer = False
        if name[0] in special_char:
            answer = False
    if name[len(name) - 1] in special_char or name[0] in special_char:
        answer = False
    return answer

def is_legal_datetime(date_time: str) -> bool:
    """
    Checks if the given date-time string follows the correct format 'yyyy/mm/dd hh:mm - yyyy/mm/dd hh:mm'.
    
    Returns:
        True if the format is correct and the end time is after the start time.
        False otherwise.
    """
    date_time = date_time.lower()
    numbers = re.findall('(\\d+)/(\\d+)/(\\d+) (\\d+):(\\d+)', date_time)
    int_numbers = []
    answer = True
    for i in numbers:
        if len(i[0]) != 4 or len(i[1]) != 2 or int(i[1]) > 12 or (len(i[2]) != 2) or (len(i[3]) != 2) or (len(i[4]) != 2):
            answer = False
            break
        if i[1] == '02' and int(i[2]) > 28:
            answer = False
        if int(i[3]) >= 24 or int(i[4]) >= 60:
            answer = False
        int_numbers.append(tuple(map(int, i)))
    if len(int_numbers) > 1:
        if int_numbers[1] <= int_numbers[0] or len(int_numbers) > 2:
            answer = False
    if len(numbers) == 0:
        answer = False
    for i in numbers:
        if (int(i[0]) % 4 == 0 and (int(i[0]) % 100 != 0 or int(i[0]) % 400 == 0)) and (i[1] == '02' and int(i[2]) > 28):
            answer = True
    return answer

def distill_log(log_file_path: str) -> Dict[int, dict]:
    success = ''
    with open(log_file_path, 'r') as file_obj:
        for i in file_obj:
            success = success + i
    b = success
    success = success.lower()
    session_value = re.findall('\\[session (\\d+)\\]', success)
    response_code = re.findall('\\: (\\d{3})\\ ', success)
    sub = re.findall('Subject: (.*)', b)
    ip = re.findall('\\[([0-9\\.]+)\\]', success)
    frm = re.findall('mail from:<([^>]+)>', success)
    to = re.findall('rcpt to:<([^>]+)>', success)
    session_value = list(set(session_value))
    outer_dict = {}
    for i in session_value:
        s_string = '\n'.join(re.findall(f'.*\\[session {i}\\].*', success))
        s_full = '\n'.join(re.findall(f'.*\\[Session {i}\\].*', b))
        response_code = re.findall('\\: (\\d{3})\\ ', s_string)
        sub = re.findall('Subject: (.*)', s_full)
        ip = re.findall('hello \\[([0-9\\.]+)\\]', s_string)
        frm = re.findall('mail from:<([^>]+)>', s_string)
        to = re.findall('rcpt to:<([^>]+)>', s_string)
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
    for i in smtp_data.keys():
        session_values.append(i)
    success = ''
    for i in smtp_data.values():
        success = success + str(i)
    ip_values = []
    ip = re.findall("'([0-9\\.]+)'", success)
    for i in ip:
        if '.' in i:
            ip_values.append(i)
    answer = []
    for i in ip_values:
        if i not in trusted_ips:
            answer.append(int(session_values[ip_values.index(i)]))
    return answer
