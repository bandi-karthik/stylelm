from typing import List

# ------------------- Question 1 ------------------- #
def create_file(lecture_name: str):
    # Create a file with the name of the lecture
    # If the file already exists, raise FileExistsError
    # No return value
    f = open(lecture_name+'.txt','x')
    f.close()
    


def take_attendance(lecture_name: str, usc_id: str, time_str: str):
    # usc_id is a 10 digit string
    # Append the attendance record to the file
    # If the record already exists, do nothing
    # You can assume that the file exists, so no need to check
    # No return value
    f= open(lecture_name+'.txt','a')
    read_f = open(lecture_name+'.txt','r')
    lines = read_f.read()
    add_entry = usc_id + ' ' +time_str
    if add_entry[:10] not in lines: # as usc_id is 10 digit string, I am writing only if the string is not present
        f.write(add_entry+"\n")
    f.close()
    read_f.close()


def late_attendance(lecture_name: str, start_time: str) -> List[bool]:
    # start_time is a string in the format of "HH:MM"
    # Return a list of booleans, where each boolean indicates whether the student was late or not
    d = open(lecture_name+'.txt','r')
    d_lines = d.readlines()
    late_arrival = []
    for i in d_lines:
        time_index = i.index(':')
        # getting time in hours and minutes from student attendence
        hours = float(i[time_index-2:time_index])
        mins = float(i[time_index+1:time_index+3])

        # hours and mins of when class started.
        hours_input = float(start_time[:2])
        mins_input = float(start_time[3:])

        # converted all the time into mins 
        late_time = (hours*60+mins) - (hours_input*60+mins_input)
        if (late_time)>= 20.0:
            late_arrival.append(True)
        else:
            late_arrival.append(False)
    d.close()
    return late_arrival



# ------------------- Question 2 ------------------- #
def compute_covariance_matrix(x: List[List[float]]) -> List[List[float]]:
    # x is matrix of size n x m
    # Return the covariance matrix of x
    # as the sample input is list inside a list
    # x = [
    # [4.0, 2.0, 0.6],
    # [4.2, 2.1, 0.59],
    # [3.9, 2.0, 0.58],
    # [4.3, 2.1, 0.62],
    # [4.1, 2.2, 0.63] ]

    rows = len(x) # 5
    columns = len(x[0]) # 3
    
    # getting mean by sum of number and its average
    mean =[]
    for i in range(columns): # 0 1 2
        initial_mean=0
        for j in range(rows): # 0 1 2 3 4
            initial_mean = initial_mean + x[j][i]
        mean.append(initial_mean/rows)

    #subtracting mean from each value.

    for i in range(columns): # 0 1 2
        for j in range(rows): # 0 1 2 3 4
            x[j][i] = x[j][i]- mean[i]

    x_cov = []

    for i in range(columns): # 0 1 2
        inner_list = []
        for j in range(columns): # 0 1 2 
            row_values = 0
            for k in range(rows): # 0 1 2 3 4
                row_values += x[k][i] * x[k][j]
            inner_list.append(row_values/(rows-1))
        
        x_cov.append(inner_list)
    return x_cov
