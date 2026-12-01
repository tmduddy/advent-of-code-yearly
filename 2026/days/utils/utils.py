def read_file(day_number: str, is_test: bool = False) -> [str]: 
    data = [];
    with open(f'data/day_{day_number}.txt', 'r') as f:
        for row in f.read_rows():
            data.append(row);

    return data
