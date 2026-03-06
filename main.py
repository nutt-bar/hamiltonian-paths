import random

full_paths = []
partial_paths = []

def get_neighbor(cell, way):
    match way:
        case 'R':
            return [1, 2, None, 4, 5, None, 7, 8, None][cell]
        case 'L':
            return [None, 0, 1, None, 3, 4, None, 6, 7][cell]
        case 'U':
            return [None, None, None, 0, 1, 2, 3, 4, 5][cell]
        case 'D':
            return [3, 4, 5, 6, 7, 8, None, None, None][cell]

def find_paths(path):
    # print(path, end=' - ')
    head = path[-1]
    valid = False
    for way in ['R', 'L', 'U', 'D']:
        neighbor = get_neighbor(head, way)
        if neighbor != None and not neighbor in path:
            valid = True
            find_paths(path + [neighbor])
    if not valid:
        if len(path) == 9 and path[::-1] not in full_paths:
            full_paths.append(path)
        elif path[::-1] not in partial_paths:
            partial_paths.append(path)

def display_path(path):
    # b = chr(9608)
    b = '@'
    grid = [[' ' for _ in range(5)] for _ in range(5)]
    def get_loc(num):
        return (2*(num//3), 2*(num%3))
    
    for i in range(9):
        temp = get_loc(i)
        grid[temp[0]][temp[1]] = '.'
    
    pos = get_loc(path[0])
    grid[pos[0]][pos[1]] = b
    
    for i in path[1:]:
        temp = get_loc(i)
        grid[temp[0]][temp[1]] = b
        grid[(pos[0]+temp[0])//2][(pos[1]+temp[1])//2] = b
        pos = temp
    for g in grid:
        print(''.join(g))
    print()

for i in range(9):
    find_paths([i])

i = 0
for p in partial_paths:
    display_path(p)
    i+=1
    if i % 5 == 0:
        input()
