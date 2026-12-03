from utils.utils import read_file


def part_1():
    data = read_file(3, False)

    squares = 0
    d = {}

    for i, row in enumerate(data[:-1]):
        for j, ch in enumerate(row[:-1]):
            if ch == "#":
                top_r_loc = []
                offset = j + 1
                for k, ch_2 in enumerate(row[offset:]):
                    if ch_2 == "#":
                        top_r_loc.append((i, k + offset))
                d[(i, j)] = top_r_loc

    for top_l, top_rs in d.items():
        top_l_row, top_l_col = top_l
        for top_r_row, top_r_col in top_rs:
            offset = top_r_col - top_l_col
            bot_row = top_l_row + offset
            if (
                bot_row < len(data[0])
                and data[bot_row][top_r_col] == "#"
                and data[bot_row][top_l_col] == "#"
            ):
                squares += 1

    return squares


def part_2():
    data = read_file(3, False)

    squares = 0
    d = {}

    for i, row in enumerate(data[:-1]):
        for j, ch in enumerate(row[:-1]):
            if ch == "#":
                top_r_loc = []
                row_offset = i
                col_offset = j + 1
                for k, row_2 in enumerate(data[row_offset:]):
                    for l, ch_2 in enumerate(row_2[col_offset:]):
                        if ch_2 == "#":
                            top_r_loc.append((k + row_offset, l + col_offset))
                d[(i, j)] = top_r_loc

    for top_l, top_rs in d.items():
        top_l_row, top_l_col = top_l
        for top_r_row, top_r_col in top_rs:
            row_offset = top_r_row - top_l_row
            col_offset = top_r_col - top_l_col

            bot_l_row = top_l_row + col_offset
            bot_l_col = top_l_col - row_offset

            bot_r_row = bot_l_row + row_offset
            bot_r_col = bot_l_col + col_offset

            if (
                (max([bot_l_row, bot_r_row]) < len(data))
                and (max([bot_l_col, bot_r_col]) < len(data[0]))
                and (min([bot_l_col, bot_r_col]) >= 0)
                and data[bot_l_row][bot_l_col] == "#"
                and data[bot_r_row][bot_r_col] == "#"
            ):
                squares += 1

    return squares


# print("part 1: ", part_1())
print("part 2: ", part_2())
