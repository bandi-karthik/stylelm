from typing import List

def create_file(lecture_name: str):
    file_obj = open(lecture_name + '.txt', 'x')
    file_obj.close()

def take_attendance(lecture_name: str, usc_id: str, time_str: str):
    file_obj = open(lecture_name + '.txt', 'a')
    read_f = open(lecture_name + '.txt', 'r')
    lines = read_f.read()
    add_entry = usc_id + ' ' + time_str
    if add_entry[:10] not in lines:
        file_obj.write(add_entry + '\n')
    file_obj.close()
    read_f.close()

def late_attendance(lecture_name: str, start_time: str) -> List[bool]:
    d = open(lecture_name + '.txt', 'r')
    d_lines = d.readlines()
    late_arrival = []
    for i in d_lines:
        time_index = i.index(':')
        hours = float(i[time_index - 2:time_index])
        mins = float(i[time_index + 1:time_index + 3])
        hours_input = float(start_time[:2])
        mins_input = float(start_time[3:])
        late_time = hours * 60 + mins - (hours_input * 60 + mins_input)
        if late_time >= 20.0:
            late_arrival.append(True)
        else:
            late_arrival.append(False)
    d.close()
    return late_arrival

def compute_covariance_matrix(x: List[List[float]]) -> List[List[float]]:
    rows = len(x)
    columns = len(x[0])
    mean = []
    for i in range(columns):
        initial_mean = 0
        for j in range(rows):
            initial_mean = initial_mean + x[j][i]
        mean.append(initial_mean / rows)
    for i in range(columns):
        for j in range(rows):
            x[j][i] = x[j][i] - mean[i]
    x_cov = []
    for i in range(columns):
        inner_list = []
        for j in range(columns):
            row_values = 0
            for item in range(rows):
                row_values += x[item][i] * x[item][j]
            inner_list.append(row_values / (rows - 1))
        x_cov.append(inner_list)
    return x_cov
