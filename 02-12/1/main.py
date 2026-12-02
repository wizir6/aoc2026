
# r o y g b v
# 0 1 2 3 4 5 


#roygbv roygbv roygbv

possible_keys = ['r', 'o', 'y', 'g', 'b', 'v']
input_index_map = {possible_keys[i]: i for i in range(len(possible_keys))}

def get_distance(a, b) -> int:
    if input_index_map[a] == input_index_map[b]:
        return len(possible_keys)
    elif input_index_map[a] < input_index_map[b]:
        return input_index_map[b] - input_index_map[a]
    else:
        return (input_index_map[b] - input_index_map[a]) % len(possible_keys)

def main():
    file = open("input.txt", "r")
    first = possible_keys[0]
    result = 0
    while True:
        second = file.read(1)
        if not second:
            break
        result += get_distance(first, second)
        first = second
    return result
        

if __name__ == "__main__":
    print(main())