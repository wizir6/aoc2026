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


def handle_key(key, input_map):
    key_count = input_map.get(key)
    if key_count:
        new_count = key_count - 1
        if new_count == 0:
            input_map.pop(key)
        else:
            input_map[key] = new_count
        return key
    else:
        return None

def get_best_key(current_key, input_map):

    for _ in range(len(possible_keys)):
        current_index = input_index_map[current_key]

        res_key = handle_key(current_key, input_map)
        if res_key is not None:
            return res_key

        new_index = (current_index - 1) % len(possible_keys)
        current_key = possible_keys[new_index]
        
    raise Exception("unexpected code")
    

def main():
    input_keys_count_map = {}
    result = 0
    file = open("input.txt", "r")
    while True:
        each = file.read(1)
        if not each:
            break
        if input_keys_count_map.get(each):
            input_keys_count_map[each] += 1
        else:
            input_keys_count_map[each] = 1
    
    first = possible_keys[0]
    while bool(input_keys_count_map.keys()):
        second = get_best_key(first, input_keys_count_map)
        result += get_distance(first, second)
        first = second
    return result
        

if __name__ == "__main__":
    print(main())