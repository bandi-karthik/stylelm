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
