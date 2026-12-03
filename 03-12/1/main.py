def main():
    tree_map_double_array = []
    with open("input.txt", "r") as fp:
        for line in fp:
            tree_map_double_array.append(list(line.strip()))
    squares_count = 0
    #print(tree_map_double_array)
    numbers_of_rows = len(tree_map_double_array)
    elements_in_row = len(tree_map_double_array[0])
    for i in range(len(tree_map_double_array) - 1):
        indexes_of_tress_on_current_line = [i for i, val in enumerate(tree_map_double_array[i]) if val == '#']
        #print("i:", i)
        #print("indexes:", indexes_of_tress_on_current_line)
        for j in range(len(indexes_of_tress_on_current_line) - 1):
            for index_to_compare_with_j in range(j + 1, len(indexes_of_tress_on_current_line)):
                distance = indexes_of_tress_on_current_line[index_to_compare_with_j] - indexes_of_tress_on_current_line[j]

         #       print("checking", indexes_of_tress_on_current_line[j], "and", indexes_of_tress_on_current_line[index_to_compare_with_j])
         #       print("their distance:", distance)
                if i + distance > numbers_of_rows - 1 or indexes_of_tress_on_current_line[j] > elements_in_row - 1 or indexes_of_tress_on_current_line[index_to_compare_with_j] > elements_in_row - 1:
                    continue
                if tree_map_double_array[i + distance][indexes_of_tress_on_current_line[j]] == '#' and tree_map_double_array[i + distance][indexes_of_tress_on_current_line[index_to_compare_with_j]] == '#':
                    squares_count += 1
    return squares_count

                

if __name__ == "__main__":
    print(main())