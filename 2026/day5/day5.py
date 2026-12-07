import timeit
from pathlib import Path
from itertools import product
from collections import deque
import re

# [A] - Appends A to the displayed value
def method_a(x, num):
    return int(str(num) + str(x))

# [*A] - Multiplies the displayed value by A
def method_b(x, num):
    return int(num) * int(x)

# [/A] - Divides the displayed value by A
def method_c(x, num):
    return int(num) // int(x)

# [A->B] - Replaces every instance of A within the displayed value with B
def method_d(x, y, num):
    return int(str(num).replace(str(x), str(y)))

# [oct] - Replaces the displayed value with the digits of its octal representation
def method_e(num):
    return int(format(int(num), 'o'))

# [bksp] - Removes the rightmost digit of the displayed value
def method_f(num):
    new_num = str(num)[:-1]
    return int(new_num) if new_num else 0

def instruction_sorter(instruction, input_num):
    if "*" in instruction:
        return method_b(int(instruction[1:]), input_num)
    elif "/" in instruction:
        return method_c(int(instruction[1:]), input_num)
    elif "->" in instruction:
        inst_num_1, inst_num_2 = instruction.split("->")
        return method_d(inst_num_1, inst_num_2, input_num)
    elif instruction == "oct":
        return method_e(input_num)
    elif instruction == "bksp":
        return method_f(input_num)
    else:
        return method_a(int(instruction), input_num)

def solve_part_one(text):
    reachable_nums = set()
    starting_num = 0

    instructions = re.findall(r"\[([^\]]+)\]", text)

    for length in range(1, 4):
        for perm in product(instructions, repeat=length):
            displayed_val = starting_num
            for instruction in perm:
                displayed_val = instruction_sorter(instruction, displayed_val)

            reachable_nums.add(displayed_val)
    print(reachable_nums)
    return sum(reachable_nums)

def solve_part_two(text):
    reachable_nums = set()
    starting_num = 0

    instructions = re.findall(r"\[([^\]]+)\]", text)

    for length in range(1, 11):
        for perm in product(instructions, repeat=length):
            displayed_val = starting_num
            for instruction in perm:
                new_val = instruction_sorter(instruction, displayed_val)
                if new_val <= 9999:
                    displayed_val = new_val
                    reachable_nums.add(displayed_val)

            reachable_nums.add(displayed_val)
    print(reachable_nums)
    print(len(reachable_nums))
    return sum(reachable_nums)

def better_part_two_solve(text):
    instructions = re.findall(r"\[([^\]]+)\]", text)

    seeding_data = [0]

    # Queue of numbers whose neighbors haven't been explored yet
    queue = deque(seeding_data)
    
    visited = set(seeding_data)
    reachable_nums = set(seeding_data)

    while queue:
        num = queue.popleft()
        for instruction in instructions:
            new_val = instruction_sorter(instruction, num)
            if new_val <= 9999 and new_val not in visited:
                visited.add(new_val)
                reachable_nums.add(new_val)
                queue.append(new_val)

    return sum(reachable_nums)


if __name__ == "__main__":
    start_time = timeit.default_timer()
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / 'input.txt'
    with open(file_path, 'r') as f:
        text = f.read()

    print(f'Challenge 1 Answer: {solve_part_one(text)}')
    print(f'Challenge 2 Answer: {better_part_two_solve(text)}')
    print("Time taken: %s" % (round(timeit.default_timer() - start_time, 8)))