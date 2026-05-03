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
