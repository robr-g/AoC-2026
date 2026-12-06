#input = "C:/Users/rpgat/Desktop/AoC 2026/Day3/input/test.txt"
input = "C:/Users/rpgat/Desktop/AoC 2026/Day3/input/puzzle.txt"

with open(input,"r") as data:
    map = []
    for line in data.read().splitlines():
        map.append(list(line))

    count = 0
    width, height = len(map[0]), len(map)
    for row in range(height-1):
        for col in range(width-1):
            if map[row][col] == "#":
                for dist in range(col+1,width):
                    if (    dist-col < height-row 
                        and map[row][dist] == "#"           #top right
                        and map[row+dist-col][col] == "#"               #bottom left
                        and map[row+dist-col][dist] == "#"  #bottom right
                       ):
                        count += 1

    print(count)