import numpy as np
size = 10
frames = 5
game_field = np.random.randint(0, 2, [size, size])
for step in range(frames):
    print("Такт", step)
    for string in game_field:
        print("".join("# " if k == 1 else ". " for k in string))
    print()
    vert = game_field.copy()
    vert[1:, :] += game_field[:-1, :]
    vert[:-1, :] += game_field[1:, :]
    gorizont = vert.copy()
    gorizont[:, 1:] += vert[:, :-1]
    gorizont[:, :-1] += vert[:, 1:]
    neighbors = gorizont - game_field
    new = (game_field == 0) & (neighbors == 3)
    die = (game_field == 1) & ((neighbors < 2) | (neighbors > 3))
    new_field = game_field.copy()
    new_field[new] = 1
    new_field[die] = 0
    game_field = new_field