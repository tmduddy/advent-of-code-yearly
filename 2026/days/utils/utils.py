def read_file(day_number: str, is_test: bool = False) -> [str]: 
    data = [];
    if is_test:
        file_name = f'data/day_{day_number}_test.txt'
    else:
        file_name = f'data/day_{day_number}.txt'

    with open(file_name, 'r') as f:
        for row in f:
            data.append(row.strip());

    return data
