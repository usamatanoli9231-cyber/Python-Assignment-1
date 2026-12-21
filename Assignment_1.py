# Assignment #1
# Name: Muhammad Usama Rafique
# Matriculation Number: 2510483020

# fills every empty cell (None) in the grid using idw
# idw = weighted average of the known cells, closer cells count more
def idw(grid):

    # lists to remember the position and value of each known cell
    known_rows = []
    known_cols = []
    known_values = []

    # visit every cell, row by row
    for row in range(len(grid)):
        for col in range(len(grid[row])):

            # if the cell has a number, save its row, column and value
            if grid[row][col] is not None:
                known_rows.append(row)
                known_cols.append(col)
                known_values.append(grid[row][col])

    # copy the grid so we can change the copy and keep the original safe
    result = []
    for row in range(len(grid)):
        new_row = []
        for col in range(len(grid[row])):
            new_row.append(grid[row][col])
        result.append(new_row)

    # no known numbers means nothing to calculate from, so return the copy
    if len(known_values) == 0:
        return result

    # visit every cell again to fill the empty ones
    for row in range(len(grid)):
        for col in range(len(grid[row])):

            # only empty cells need a new value
            if grid[row][col] is None:

                # totals start at 0 and grow with each known cell
                weighted_sum = 0
                total_weight = 0

                # compare this empty cell with each known cell
                for i in range(len(known_values)):

                    # how far apart the cells are in rows and columns
                    row_gap = row - known_rows[i]
                    col_gap = col - known_cols[i]

                    # straight-line distance using pythagoras
                    distance = (row_gap ** 2 + col_gap ** 2) ** 0.5

                    # weight = 1 / distance squared, so a small distance gives a big weight
                    weight = 1 / (distance ** 2)

                    # add this known cell to both totals
                    weighted_sum = weighted_sum + known_values[i] * weight
                    total_weight = total_weight + weight

                # new value = weighted sum divided by total weight
                result[row][col] = weighted_sum / total_weight

    return result


# example grid from the assignment, None means the value is missing
example_input = [
    [1.0, None, 3.0],
    [None, None, 2.0],
    [4.0, 5.0, None]
]

# run the function on the example grid
output = idw(example_input)

# print the original grid and the new grid side by side
print("Original:            Interpolated:")
for i in range(len(example_input)):
    print(example_input[i], "    ", output[i])