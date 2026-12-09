instructions = set({"r", "o", "y", "g", "b", "v"})
bad_instruction = "?"
total_instructions = 0


def min_pattern_length(s: str) -> int:
    n = len(s)
    for p in range(1, n + 1):
        slots = {}
        valid = True
        for i, ch in enumerate(s):
            if ch != bad_instruction:
                r = i % p
                if r in slots and slots[r] != ch:
                    valid = False
                    break
                slots[r] = ch
        if valid:
            return p
    return n


with open("input.txt", "r") as data:
    barcodes = [line.strip() for line in data]

    for barcode in barcodes:
        total_instructions += min_pattern_length(barcode)

print(f"Total Instructions should be {total_instructions}")
