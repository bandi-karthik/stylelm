import sys
import time
import random
from blackbox import BlackBox

RESERVOIR_SIZE = 100
SNAPSHOT_INDEXES = (0, 20, 40, 60, 80)


def update_reservoir(reservoir, user_id, sequence_number):
    if sequence_number <= RESERVOIR_SIZE:
        reservoir.append(user_id)
        return

    replacement_probability = RESERVOIR_SIZE / sequence_number
    if random.random() < replacement_probability:
        replace_index = random.randint(0, RESERVOIR_SIZE - 1)
        reservoir[replace_index] = user_id


def reservoir_snapshot(sequence_number, reservoir):
    selected_users = [reservoir[index] for index in SNAPSHOT_INDEXES]
    return (sequence_number, *selected_users)


def write_reservoir_output(output_path, snapshots):
    with open(output_path, 'w') as output_file:
        output_file.write('seqnum,0_id,20_id,40_id,60_id,80_id\n')
        for row in snapshots:
            output_file.write(','.join(map(str, row)) + '\n')


if __name__ == "__main__":
    start_time = time.time()
    input_file = sys.argv[1]
    stream_size = int(sys.argv[2])
    ask_count = int(sys.argv[3])
    output_file = sys.argv[4]

    random.seed(553)
    black_box = BlackBox()
    reservoir = []
    sequence_number = 0
    snapshots = []

    for _ in range(ask_count):
        for user_id in black_box.ask(input_file, stream_size):
            sequence_number += 1
            update_reservoir(reservoir, user_id, sequence_number)
        snapshots.append(reservoir_snapshot(sequence_number, reservoir))

    write_reservoir_output(output_file, snapshots)
    print(f"Duration: {time.time() - start_time}")
