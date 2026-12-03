import timeit
from pathlib import Path

def input_cleaner(text):
    lines = text.split('\n')

    grid= []
    for line in lines:
        grid.append(list(line))

    return grid

def grid_finder(grid):

    grid_count = 0
    
    current_position = ()
    for y_index, row in enumerate(grid):
        for x_index, coord in enumerate(row):
            current_position = (x_index,y_index)
            if coord == "#":
                edge=""
                top_edge_pos = x_index
                top_length = 0
                x1 = x_index

                while top_edge_pos < (len(row)-1):
                    top_edge_pos += 1
                    edge = row[top_edge_pos]
                    top_length +=1

                    if edge == "#":
                        x2 = top_edge_pos
                        # check now that a # exists in the coord positions the length below
                        print(f"Length: {top_length}")
                        bottom_row = y_index + top_length
                        if bottom_row < len(grid):
                            if grid[bottom_row][x1] == "#" and grid[bottom_row][x2] == "#":
                                grid_count += 1
                            else:
                                pass



    return grid_count

def wonky_grid_finder(grid):
  grid_count = 0
  trees = set()

  for y_index, row in enumerate(grid):
    for x_index, coord in enumerate(row):
      if coord == "#":
        trees.add((x_index, y_index))

  for x1, y1 in trees:
    for x2, y2 in trees:
      if (x1, y1) == (x2, y2):
        continue

      dx = x2 - x1
      dy = y2 - y1

      # Rotate the edge vector (dx, dy) 90 degrees counter-clockwise to get (-dy, dx)
      p3 = (x1 - dy, y1 + dx)
      p4 = (x2 - dy, y2 + dx)

      if p3 in trees and p4 in trees:
        grid_count += 1

  # Each square has 4 directed edges, so divide by 4 to remove duplicates
  return grid_count // 4

if __name__ == "__main__":
    start_time = timeit.default_timer()
    script_dir = Path(__file__).resolve().parent
    file_path = script_dir / 'input3.txt'
    with open(file_path, 'r') as f:
        text = f.read()
    lines = input_cleaner(text)
    print(f'Challenge 1 Answer: {grid_finder(lines)}')
    print(f'Challenge 2 Answer: {wonky_grid_finder(lines)}')
    print("Time taken: %s" % (round(timeit.default_timer() - start_time, 8)))