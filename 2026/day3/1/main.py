with open("../input.txt", "r") as f:
    # Creates a list of lists: grid[row][col]
    grid = [list(line.strip()) for line in f if line.strip()]


trees = {
    (r, c) for r, row in enumerate(grid) for c, col in enumerate(row) if col == "#"
}
square_aligned_trees = 0
for r0, c0 in trees:
    for r1, c1 in trees:
        if r0 == r1 and c1 > c0:
            square_size = c1 - c0
            if (r0 + square_size, c0) in trees and (r1 + square_size, c1) in trees:
                square_aligned_trees += 1

            # to make a square... add distance to row and use c0..

print(square_aligned_trees)
