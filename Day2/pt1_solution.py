#input = "C:/Users/rpgat/Desktop/AoC 2026/Day2/input/test.txt"
input = "C:/Users/rpgat/Desktop/AoC 2026/Day2/input/puzzle.txt"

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
    print(roygbv_distance(data.read()))

	