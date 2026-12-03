def parse_rows(lines):
    # rows[r] = set of columns with a tree in row r
    return [{col for col, char in enumerate(line.strip()) if char == "#"} for line in lines]


with open("003.txt") as f:
    rows = parse_rows(f)

square_count = 0
for top, top_trees in enumerate(rows):
    for left in top_trees:
        for right in top_trees:
            side = right - left
            bottom = top + side
            if side > 0 and bottom < len(rows) and left in rows[bottom] and right in rows[bottom]:
                square_count += 1

print(square_count)


trees = {(row, col) for row, cols in enumerate(rows) for col in cols}

edge_count = 0
for start_row, start_col in trees:
    for end_row, end_col in trees:
        if (start_row, start_col) == (end_row, end_col):
            continue

        step_row, step_col = end_col - start_col, start_row - end_row
        if (start_row + step_row, start_col + step_col) in trees and (end_row + step_row, end_col + step_col) in trees:
            edge_count += 1

print(edge_count // 4)
