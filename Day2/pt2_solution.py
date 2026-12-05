#input = "C:/Users/rpgat/Desktop/AoC 2026/Day2/input/test.txt"
input = "C:/Users/rpgat/Desktop/AoC 2026/Day2/input/puzzle.txt"

def roygbv_distance(path,colours):
    track = {
        colours[0]: [6,1,2,3,4,5],
		colours[1]: [5,6,1,2,3,4],
		colours[2]: [4,5,6,1,2,3],
		colours[3]: [3,4,5,6,1,2],
		colours[4]: [2,3,4,5,6,1],
		colours[5]: [1,2,3,4,5,6]
        }
    
    roygbv_index = {
        colours[0]: 0,
        colours[1]: 1,
        colours[2]: 2,
        colours[3]: 3,
        colours[4]: 4,
        colours[5]: 5
    }

    current = colours[0]
    count = 0

    for step in list(path):
        count += track[current][roygbv_index[step]]
        current = step

    return count


with open(input,"r") as data:
    print(roygbv_distance(data.read(),"roygbv"))
