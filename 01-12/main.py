import os

def main():
    file = open("input.txt", "r")
    parsed_map = {}
    for line in file:
        each_int = int(line.strip())
        if parsed_map.get(each_int):
            parsed_map[each_int] += 1
        else:
            parsed_map[each_int] = 1
    
    sorted_map = dict(sorted(parsed_map.items(), key=lambda item: item[1], reverse=False))
    print(sorted_map)



if __name__ == "__main__":
    main()