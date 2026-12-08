with open("../input.txt", "r") as f:
    # Creates a list of lists: grid[row][col]
    grid = [list(line.strip()) for line in f if line.strip()]

# Now I need to account for rotated trees...
trees = {
    (r, c) for r, row in enumerate(grid) for c, col in enumerate(row) if col == "#"
}

square_aligned_trees = set()
for r0, c0 in trees:
    for r1, c1 in trees:
        # square is flat on a single row.
        if r0 == r1 and c1 > c0:
            square_size = c1 - c0
            if (r0 + square_size, c0) in trees and (r1 + square_size, c1) in trees:
                square = [(r0,c0), (r1,c1),(r0 + square_size, c0), (r1 + square_size, c1)]
                square = tuple(sorted(square))
                square_aligned_trees.add(square)
            # to make a square... add distance to row and use c0..
for r0, c0 in trees:
    for r1, c1 in trees:
        # How do we determine distance to the next corner when the square is rotated?
        if (r0, c0) == (r1, c1):
            continue
        dr, dc = r1 - r0, c1 - c0
        if (r1 + dc, c1 - dr) in trees and (r0 + dc, c0 - dr) in trees:
            #combine all 4 points as a tuple...
            square = [(r0,c0), (r1,c1),(r1 + dc, c1 - dr), (r0 + dc, c0 - dr)]
            square = tuple(sorted(square))
            square_aligned_trees.add(square)

# Answer is the length of square_aligned_trees)
print(len(square_aligned_trees))
