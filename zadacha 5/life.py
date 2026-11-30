import random
size = 10
frames = 5
def create_field():
    field = []
    for i in range(size):
        row = []
        for j in range(size):
            row.append(random.randint(0, 1))
        field.append(row)
    return field


def draw(field, step):
    print("Такт", step)
    for i in range(size):
        line = ""
        for j in range(size):
            if field[i][j] == 1:
                line = line + "# "
            else:
                line = line + ". "
        print(line)
    print()


def count_neighbors(field, i, j):
    neighbors = 0
    for di in [-1, 0, 1]:
        for dj in [-1, 0, 1]:
            if di == 0 and dj == 0:
                continue
            ni = i + di
            nj = j + dj
            if ni >= 0 and ni < size and nj >= 0 and nj < size:
                neighbors = neighbors + field[ni][nj]
    return neighbors

def next_field(field):
    new_field = []
    for i in range(size):
        new_field.append([0] * size)
    for i in range(size):
        for j in range(size):
            neighbors = count_neighbors(field, i, j)
            if field[i][j] == 0:
                if neighbors == 3:
                    new_field[i][j] = 1
            else:
                if neighbors < 2 or neighbors > 3:
                    new_field[i][j] = 0
                else:
                    new_field[i][j] = 1
    return new_field

game_field = create_field()

for step in range(frames):
    draw(game_field, step)
    game_field = next_field(game_field)