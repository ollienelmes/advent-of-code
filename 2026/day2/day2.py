import timeit
from pathlib import Path
from itertools import permutations

def input_cleaner(text):
    lines = list(text)
    return lines

def distance_counter(lines):
    rainbow = "roygbv"
    distance_count = 0
    current_position = "r"

    for target_letter in lines:
        if current_position == target_letter:
            distance_count += 6
        else:
            target_index = rainbow.index(target_letter)
            current_index = rainbow.index(current_position)
            print(f"current_index: {current_index}:{current_position} // target_index: {target_index}:{target_letter}")
            if target_index > current_index:
                distance_count += (target_index - current_index)
            elif current_index > target_index:
                diff = 0
                while current_index != target_index:
                    if current_index < 5:
                        current_index += 1
                        diff +=1
                    elif current_index == 5:
                        current_index = 0
                        diff +=1

                distance_count += diff


            current_position = target_letter
            print(distance_count)
            
    return distance_count

def max_distance(lines):
    rainbow = "roygbv"
    perms = ["".join(p) for p in permutations(rainbow)]

    combo_dict = {}

    for perm in perms:
        combo_dict[perm] = distance_counter(perm)

    max_arrangement, max_val = max(combo_dict.items(), key=lambda item: item[1])

    print(f"Arrangement with Highest Distance: {max_arrangement}")

    letter_count = {}
    for letter in lines:
        if letter not in letter_count:
            letter_count[letter] = 1
        else:
            letter_count[letter] += 1

    new_instructions = ""
    for letter in max_arrangement:
        if letter in letter_count:
            new_instructions += letter * letter_count[letter]

    return distance_counter(new_instructions)

if __name__ == "__main__":
    start_time = timeit.default_timer()
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / 'input2.txt'
    with open(file_path, 'r') as f:
        text = f.read()
    lines = input_cleaner(text)
    print(f'Challenge 1 Answer: {distance_counter(lines)}')
    print(f'Challenge 2 Answer: {max_distance(lines)}')
    print("Time taken: %s" % (round(timeit.default_timer() - start_time, 8)))