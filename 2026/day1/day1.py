import math
import timeit
from pathlib import Path

def input_cleaner(text):
    lines = text.split('\n')

    return lines

def id_counter(lines):
    id_count = {}
    for num in lines:
        if num not in id_count:
            id_count[num] = 1
        else:
            id_count[num] += 1

    id_descending = sorted(id_count.items(), key=lambda x: x[1], reverse=True)
    id_ascending = sorted(id_count.items(), key=lambda x: x[1])

    top_3_values = [int(key) for key, value in id_descending[:3]]
    bottom_3_values = [int(key) for key, value in id_ascending[:3]]

    return math.prod(top_3_values), math.prod(bottom_3_values)


if __name__ == "__main__":
    start_time = timeit.default_timer()
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / 'input1.txt'
    with open(file_path, 'r') as f:
        text = f.read()
    lines = input_cleaner(text)
    print(f'Challenge 1 Answer: {id_counter(lines)[0]}')
    print(f'Challenge 2 Answer: {id_counter(lines)[1]}')
    print("Time taken: %s" % (round(timeit.default_timer() - start_time, 8)))