def read_file(file_path):
    with open(file_path, 'r') as file:
        data = file.readlines()
    data = [line.strip() for line in data if line is not None or line != '']
    data = [int(line[1:])*(-1 if line[0] == 'L' else 1) for line in data]
    return data

def turn_dial_from_beginning(data):
    begin_pos = 50
    zero_counter = 0
    for move in data:
        begin_pos += move
        if begin_pos % 100 == 0:
            zero_counter += 1
    return zero_counter

def __main__():
    print("Let's get crackin'!")
    
    print("For test case:")
    data = read_file("test.txt")
    print(data)
    zero_counter = turn_dial_from_beginning(data)
    print(f"The dial returned to 0 a total of {zero_counter} times.")
    
    print("\nFor actual case:")
    data = read_file("input.txt")
    # print(data)
    zero_counter = turn_dial_from_beginning(data)
    print(f"The dial returned to 0 a total of {zero_counter} times.")
    
if __name__ == "__main__":
    __main__()