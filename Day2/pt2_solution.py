#input = "C:/Users/rpgat/Desktop/AoC-2026/Day2/input/test.txt"
input = "C:/Users/rpgat/Desktop/AoC-2026/Day2/input/puzzle.txt"

def longest_path(path):
    #we can look at the puzzle input and see that it includes only roybv, so best order is rvbyo

    count = [0,0,0,0,0]
    for char in list(path):
        if char == "r": count[0] += 1;
        elif char == "v": count[1] += 1;
        elif char == "b": count[2] += 1;
        elif char == "y": count[3] += 1;
        elif char == "o": count[4] += 1;

    new_path = ("r"*count[0])+("v"*count[1])+("b"*count[2])+("y"*count[3])+("o"*count[4])

    return new_path

def roygbv_distance(path):
    
    track = {
        "r": [6,1,2,3,4,5],
		"o": [5,6,1,2,3,4],
		"y": [4,5,6,1,2,3],
		"g": [3,4,5,6,1,2],
		"b": [2,3,4,5,6,1],
		"v": [1,2,3,4,5,6]
        }
    
    roygbv_index = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5
    }

    current = "r"
    count = 0

    for step in list(path):
        count += track[current][roygbv_index[step]]
        current = step

    return count


with open(input,"r") as data:
    print(roygbv_distance(longest_path(data.read())))




	