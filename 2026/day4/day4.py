import timeit
from pathlib import Path
import re
import itertools

def input_cleaner(text):
    lines = text.split('\n')

    return lines

def instruction_generator(line):
    line_length = len(line)
    unique_chars = list(set(line) - {'?'})

    for r in range(1, line_length + 1):
        for p in itertools.product(unique_chars, repeat=r):
            combo = ''.join(p)
            
            # Repeat combo enough times to cover line_length, then slice to exact length
            full_pattern = (combo * (line_length // r + 1))[:line_length]
            
            if all(l_char == '?' or l_char == p_char for l_char, p_char in zip(line, full_pattern)):
                return combo


def instruction_parser(lines):
    instruction_count = 0
    rainbow = ['r','o','y','g','b','v']

    for line in lines:
        if any(colour in line for colour in rainbow):
            instruction = instruction_generator(line)
            instruction_count += len(instruction)
        else:
            instruction_count+=1

    return instruction_count

def new_instruction_parser(line):
    joined_line = "".join(line)
    line_length = len(joined_line)

    for r in range(1, line_length +1):
        valid = True
        # Checking a given chunk size
        for chunk in range(r):
            # For a given chunk, check what colours are appearing with a set position
            chars = set(joined_line[chunk::r]) - {'?'}

            # If there are more than 1 colours found in this list then the chunk cannot work
            # i.e. it cannot be repeated
            if len(chars) > 1:
                valid = False
                break

        if valid:
            return r

if __name__ == "__main__":
    start_time = timeit.default_timer()
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / 'input.txt'
    with open(file_path, 'r') as f:
        text = f.read()
    lines = input_cleaner(text)
    print(f'Challenge 1 Answer: {instruction_parser(lines)}')
    print(f'Challenge 2 Answer: {new_instruction_parser(lines)}')
    print("Time taken: %s" % (round(timeit.default_timer() - start_time, 8)))