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
