from typing import List

def read_integers() -> List[int]:
    line = input().split(",")
    for n in range(len(line)):
        line[n] = int(line[n])
    return line

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
