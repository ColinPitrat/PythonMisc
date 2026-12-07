#!/usr/bin/python
# -*- coding: utf8 -*-"

import copy
import itertools
import os
import pygame
import random
import sys
import time

COLORS = [
    pygame.Color(255, 0, 0),     # Red
    pygame.Color(255, 128, 0),   # Orange
    pygame.Color(255, 255, 0),   # Yellow
    pygame.Color(128, 255, 128), # Light green
    pygame.Color(0, 128, 0),     # Dark green
    pygame.Color(180, 200, 255), # Light blue
    pygame.Color(0, 0, 255),     # Dark blue
    pygame.Color(255, 128, 255), # Pink
    pygame.Color(128, 0, 128),   # Purple
]

LEVELS_PER_ROW = 8
LEVELS_COLUMNS = 10

def has_duplicates(elems):
    dups = [x for x in set(elems) if elems.count(x) > 1]
    for d in dups:
        if d != ".":
            return True
    return False


class SudokuBoard(object):

    def __init__(self, filename="", difficulty=0):
        if filename != "":
            try:
                with open(filename, "r") as file:
                    rows = file.readlines()
                    self._board = [[c.strip() for c in row.split(',')] for row in rows]
            except:
                self._board = [['.' for _ in range(9)] for _ in range(9)]
                hints=35-difficulty
                print(f"Generating '{filename}' of difficulty {difficulty} with {hints} hints")
                if self.generate(hints):
                    with open(filename, "w") as file:
                        for row in self._board:
                            file.write(",".join(row) + "\n")
        else:
            self._board = [['.' for _ in range(9)] for _ in range(9)]
        self._initial_board = copy.deepcopy(self._board)
        self._background = None
        self._scale_factor = None

    def __str__(self):
        result = "╔═══╦═══╦═══╗\n"
        for i, row in enumerate(self._board):
            if i in [3,6]:
                result += "╠═══╬═══╬═══╣\n"
            result += "║"
            for j, cell in enumerate(row):
                result += cell
                if j % 3 == 2:
                    result += "║"
            result += "\n"
        result += "╚═══╩═══╩═══╝\n"
        return result

    def __hash__(self):
        # TODO: optimize!
        return hash(self.__str__())

    def __eq__(self, other):
        # TODO: optimize!
        return self.__str__() == other.__str__()

    def is_valid(self):
        # Check rows
        for i in range(9):
            elems = [self._board[i][j] for j in range(9)]
            if has_duplicates(elems):
                return False
        # Check columns
        for j in range(9):
            elems = [self._board[i][j] for i in range(9)]
            if has_duplicates(elems):
                return False
        # Check squares
        for i in range(3):
            for j in range(3):
                elems = [self._board[3*i+k][3*j+l] for k in range(3) for l in range(3)]
                if has_duplicates(elems):
                    return False
        return True

    def is_full(self):
        return all([c != '.' for row in self._board for c in row])

    def won(self):
        return self.is_full() and self.is_valid()

    def set_cell(self, i, j, val):
        if isinstance(val, int):
            if val > 0:
                val = str(val)
            elif val == -1:
                val = '.'
            else:
                raise ValueError(f"Expected str or int between 0 and 9, got {val}")
        if not isinstance(val, str):
            raise ValueError(f"Expected str, got {val}")
        try:
            if self._initial_board[i][j] == '.':
                self._board[i][j] = val
        except:
            pass

    def draw(self, surface):
        self._background = pygame.image.load(os.path.join("resources", "sudoku_board.png"))
        self._scale_factor = min(
            surface.get_width() / self._background.get_width(),
            surface.get_height() / self._background.get_height()
        )
        self._background = pygame.transform.scale_by(self._background, self._scale_factor)
        surface.blit(self._background, (0, 0))
        # First cell at 76, 87
        # Cell centers at 55 apart, with an extra 2 pixels for wider separators.
        for (i, row) in enumerate(self._board):
            for (j, cell) in enumerate(row):
                x = (77+55*j+2*(j//3))*self._scale_factor
                y = (87+55*i+2*(i//3))*self._scale_factor
                if self._board[i][j] != '.':
                    val = int(self._board[i][j]) - 1
                    pygame.draw.circle(surface, COLORS[val], (x, y), 20*self._scale_factor)

    def click_at(self, x, y, selected_color):
        if self._scale_factor:
            gx, gy = int((x/self._scale_factor-76+27)/55), int((y/self._scale_factor-87+27)/55)
            self.set_cell(gy, gx, selected_color)
        else:
            print("ERROR: Unknown scale_factor! Didn't draw the board yet?")

    def update_candidates(self):
        self._candidates = dict()
        for i in range(9):
            for j in range(9):
                if self._board[i][j] == '.':
                    self._candidates[(i,j)] = [str(x+1) for x in range(9)]
                else:
                    self._candidates[(i,j)] = [self._board[i][j]]
        for i in range(9):
            for j in range(9):
                if self._board[i][j] == '.':
                    continue
                v = self._board[i][j]
                # Remove element from candidates in column
                for k in range(9):
                    if k == i:
                        continue
                    if v in self._candidates[(k,j)]:
                        self._candidates[(k,j)].remove(v)
                # Remove element from candidates in line
                for l in range(9):
                    if l == j:
                        continue
                    if v in self._candidates[(i,l)]:
                        self._candidates[(i,l)].remove(v)
                # Remove element from candidates in square
                si, sj = i//3, j//3
                for k in range(3):
                    for l in range(3):
                        if k == 0 and l == 0:
                            continue
                        if v in self._candidates[(3*si+k,3*sj+l)]:
                            self._candidates[(3*si+k,3*sj+l)].remove(v)

    def solve_naive(self):
        for i in range(9):
            for j in range(9):
                if self._board[i][j] == '.':
                    for v in range(9):
                        self._board[i][j] = str(v+1)
                        if self.is_full() and self.is_valid():
                            return True
                        if self.is_valid():
                            if self.solve_naive():
                                return True
                        self._board[i][j] = '.'
                    return False
        return False

    def solve_smart(self):
        self.update_candidates()
        positions = list(itertools.product(range(9), range(9)))
        positions = [p for p in positions if self._board[p[0]][p[1]] == '.']
        positions = sorted(positions, key=lambda p: len(self._candidates[p]))
        for (i, j) in positions:
            if self._board[i][j] == '.':
                for v in self._candidates[(i,j)]:
                    self._board[i][j] = v
                    if self.is_full() and self.is_valid():
                        return True
                    if self.is_valid():
                        if self.solve_smart():
                            return True
                    self._board[i][j] = '.'
                return False
        return False

    def solve(self):
        return self.solve_smart()

    def count_solutions_naive(self):
        result=0
        for i in range(9):
            for j in range(9):
                if self._board[i][j] == '.':
                    for v in range(9):
                        self._board[i][j] = str(v+1)
                        if self.is_full() and self.is_valid():
                            result += 1
                        elif self.is_valid():
                            result += self.count_solutions_naive()
                        self._board[i][j] = '.'
                    return result
        return result

    def count_solutions_smart(self):
        self.update_candidates()
        result=0
        positions = list(itertools.product(range(9), range(9)))
        positions = [p for p in positions if self._board[p[0]][p[1]] == '.']
        positions = sorted(positions, key=lambda p: len(self._candidates[p]))
        for (i, j) in positions:
            if self._board[i][j] == '.':
                for v in self._candidates[(i,j)]:
                    self._board[i][j] = v
                    if self.is_full() and self.is_valid():
                        result += 1
                    elif self.is_valid():
                        result += self.count_solutions_smart()
                    self._board[i][j] = '.'
                return result
        return result

    def count_solutions(self):
        return self.count_solutions_smart()

    def _gather_multiple_solutions(self, solutions, max_solutions=100000):
        if len(solutions) >= max_solutions:
            #print(f"Found {len(solutions)} solutions, stopping early")
            return
        self.update_candidates()
        positions = list(itertools.product(range(9), range(9)))
        positions = [p for p in positions if self._board[p[0]][p[1]] == '.']
        positions = sorted(positions, key=lambda p: len(self._candidates[p]))
        for (i, j) in positions:
            if self._board[i][j] == '.':
                for v in self._candidates[(i,j)]:
                    self._board[i][j] = v
                    if self.is_full() and self.is_valid():
                        solutions.add(copy.deepcopy(self))
                        #print(f"Found 1 solution:\n{self}")
                    elif self.is_valid():
                        self._gather_multiple_solutions(solutions, max_solutions)
                    self._board[i][j] = '.'
                return
        return

    def gather_multiple_solutions(self):
        solutions = set()
        self._gather_multiple_solutions(solutions)
        return solutions

    def find_cell_with_multiple_options(self, solutions):
        positions = list(itertools.product(range(9), range(9)))
        random.shuffle(positions)
        best_result = (-1, -1, set())
        best_num = 0
        for i,j in positions:
            options = set()
            for s in solutions:
                options.add(s._board[i][j])
            if len(options) > best_num:
                best_num = len(options)
                best_result = (i, j, copy.deepcopy(next(iter(options))))
        return best_result

    def has_multiple_solutions_naive(self):
        result=0
        for i in range(9):
            for j in range(9):
                if self._board[i][j] == '.':
                    for v in range(9):
                        self._board[i][j] = str(v+1)
                        if self.is_full() and self.is_valid():
                            result += 1
                        elif self.is_valid():
                            multi, nb = self.has_multiple_solutions_naive()
                            if multi:
                                return multi, nb
                            result += nb
                        self._board[i][j] = '.'
                    return result > 1, result
        return result > 1, result

    def has_multiple_solutions_smart(self):
        self.update_candidates()
        result=0
        positions = list(itertools.product(range(9), range(9)))
        positions = [p for p in positions if self._board[p[0]][p[1]] == '.']
        positions = sorted(positions, key=lambda p: len(self._candidates[p]))
        for (i, j) in positions:
            if self._board[i][j] == '.':
                for v in self._candidates[(i,j)]:
                    self._board[i][j] = v
                    if self.is_full() and self.is_valid():
                        result += 1
                    elif self.is_valid():
                        multi, nb = self.has_multiple_solutions_smart()
                        if multi:
                            return multi, nb
                        result += nb
                    self._board[i][j] = '.'
                return result > 1, result
        return result > 1, result

    def has_multiple_solutions(self):
        return self.has_multiple_solutions_smart()[0]

    def remove_beads(self, to_remove, memoize, cant_remove):
        if to_remove == 0:
            return True
        key = str(to_remove) + ":" + str(self._board)
        if key in memoize:
            return False
        lines = list(range(9))
        columns = list(range(9))
        random.shuffle(lines)
        random.shuffle(columns)
        print(f"Trying to remove bead {to_remove}")
        attempts = 0
        max_attempts = 15
        this_cant_remove = copy.deepcopy(cant_remove)
        for i, j in itertools.product(lines, columns):
            if self._board[i][j] == '.':
                continue
            if (i,j) in cant_remove:
                continue
            saved = self._board[i][j]
            self._board[i][j] = '.'
            # There must be a single solution for the grid to be an interesting puzzle.
            tocheck = copy.deepcopy(self)
            #if tocheck.count_solutions() > 1:
            if tocheck.has_multiple_solutions():
                self._board[i][j] = saved
                this_cant_remove.add((i,j))
                continue
            attempts += 1
            if attempts > max_attempts:
                break
            if self.remove_beads(to_remove-1, memoize, this_cant_remove):
                return True
            self._board[i][j] = saved
        memoize.add(key)
        return False

    def generate_old(self, hints):
        assert hints < 50
        assert hints > 17
        # We place 5 hints so that we generate a random sudoku board by solving it.
        for h in range(5):
            working_hint = False
            while not working_hint:
                found = False
                while not found:
                    i = random.randint(0, 8)
                    j = random.randint(0, 8)
                    if self._board[i][j] == '.':
                        found = True
                vals = list(range(9))
                random.shuffle(vals)
                for v in vals:
                    self._board[i][j] = str(v+1)
                    if not self.is_valid():
                        print("Invalid, remove the bead")
                        self._board[i][j] = '.'
                        continue
                    tocheck = copy.deepcopy(self)
                    if not tocheck.solve():
                        print("Not solvable, remove the bead")
                        self._board[i][j] = '.'
                        continue
                    working_hint = True
                    print(f"Adding {v} at {i,j}")
                    break
        self.solve()
        memoize = set()
        cant_remove = set()
        if not self.remove_beads(81-hints, memoize, cant_remove):
            print(f"Couldn't generate a solvable grid with {hints} hints")
            return False
        return True

    def generate(self, hints):
        assert hints < 50
        assert hints > 17
        placed = 0
        # We place 5 hints so that we generate a random sudoku board by solving it.
        # TODO: find the sweet spot
        for h in range(10):
            working_hint = False
            while not working_hint:
                found = False
                while not found:
                    i = random.randint(0, 8)
                    j = random.randint(0, 8)
                    if self._board[i][j] == '.':
                        found = True
                vals = list(range(9))
                random.shuffle(vals)
                for v in vals:
                    self._board[i][j] = str(v+1)
                    if not self.is_valid():
                        print("Invalid, remove the bead")
                        self._board[i][j] = '.'
                        continue
                    tocheck = copy.deepcopy(self)
                    if not tocheck.solve():
                        print("Not solvable, remove the bead")
                        self._board[i][j] = '.'
                        continue
                    working_hint = True
                    print(f"Adding {v} at {i,j}")
                    placed += 1
                    break
        tocheck = copy.deepcopy(self)
        if not tocheck.solve():
            raise Exception(f"Not solvable, this is a logic error:\n{self}")
        while placed < hints:
            print("Gathering solutions")
            solutions = self.gather_multiple_solutions()
            print(f"Gathered {len(solutions)} solutions")
            if len(solutions) == 0:
                raise Exception(f"Unexpected: no solution for:\n{self}\n")
            elif len(solutions) > 1:
                i, j, v = self.find_cell_with_multiple_options(solutions)
                if v:
                    self._board[i][j] = v
                    placed += 1
                    print(f"Adding {v} at {i,j} (one among multiple options)")
            else:
                # There's only one solution, no need to solve again, let's just add some random hints
                for _ in range(placed, hints):
                    found = False
                    while not found:
                        i = random.randint(0, 8)
                        j = random.randint(0, 8)
                        if self._board[i][j] == '.':
                            found = True
                    v = next(iter(solutions))[i][j]
                    self._board[i][j] = v
                    placed += 1
                    print(f"Adding {v} at {i,j} (only option)")
        # Sanity check, we must have one and only one solution
        has_multiple, num_solutions = self.has_multiple_solutions_smart()
        if has_multiple:
            print(f"Generated board has multiple solutions, we need 1")
            return False
        if num_solutions != 1:
            print(f"Generated board has {num_solutions} solutions, we need 1")
            return False
        print(f"Generated board has exactly 1 solution.")
        return True


class Game(object):

    def __init__(self, filename="game.sav"):
        self._filename = filename
        try:
            with open(self._filename, "r") as file:
                self._unlocked = int(file.read().strip())
        except:
            print(f"Warning: {filename} not found, assuming this is the first execution")
            self._unlocked = 0

    def menu(self, screen):
        while True:
            for event in pygame.event.get():
                if event.type==pygame.QUIT:
                    return -1
                if event.type==pygame.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        x, y = event.pos
                        gx, gy = (x - 55), (y - 55)
                        if gx % 100 < 85 and gy % 100 < 85:
                            gx, gy = gx // 100, gy // 100
                            if gx < LEVELS_PER_ROW:
                                level = LEVELS_PER_ROW*gy + gx + 1
                                if level <= self._unlocked+1:
                                    return level
            screen.fill(pygame.Color(255, 255, 255))
            square = pygame.image.load(os.path.join("resources", "rounded_square.png"))
            square = pygame.transform.scale(square, (100, 100))
            lock = pygame.image.load(os.path.join("resources", "padlock.png"))
            lock = pygame.transform.scale(lock, (60, 60))
            for i in range(LEVELS_COLUMNS):
                for j in range(LEVELS_PER_ROW):
                    screen.blit(square, (50+100*j, 50+100*i))
                    if 8*i+j > self._unlocked:
                        screen.blit(lock, (50+100*j+20, 50+100*i+20))
            # Debug code: draw the limits corresponding to the mouse clicks logic
            if False:
                lx = 55
                while lx < LEVELS_PER_ROW*100+55:
                    pygame.draw.line(screen, pygame.Color(255, 0, 0), (lx, 0), (lx, screen.get_height()))
                    lx += 85
                    pygame.draw.line(screen, pygame.Color(255, 0, 0), (lx, 0), (lx, screen.get_height()))
                    lx += 15
                ly = 55
                while ly < LEVELS_COLUMNS*100+55:
                    pygame.draw.line(screen, pygame.Color(0, 0, 255), (0, ly), (screen.get_width(), ly))
                    ly += 85
                    pygame.draw.line(screen, pygame.Color(0, 0, 255), (0, ly), (screen.get_width(), ly))
                    ly += 15
            pygame.display.flip()
        return 0

    def unlock_next(self, action):
        if action >= self._unlocked:
            self._unlocked += 1

    def save(self):
        with open(self._filename, "w") as file:
            file.write(str(self._unlocked))


def playgame(screen, action):
    selected_color = 1
    playarea = pygame.Surface((900, 900))
    difficulty = min(action//5, 15)
    board = SudokuBoard(filename=f"boards/level{action}.sud", difficulty=difficulty)
    exit = False
    while not exit:
        selector = pygame.Surface((900, 100))
        commands = pygame.Surface((900, 100))
        for i, c in enumerate(COLORS):
            if selected_color == i+1:
                pygame.draw.circle(selector, pygame.Color(255, 255, 255), (80*(i+1), 50), 30)
            pygame.draw.circle(selector, COLORS[i], (80*(i+1), 50), 25)
        if selected_color == -1:
            pygame.draw.circle(selector, pygame.Color(255, 255, 255), (80*10, 50), 30)
        delete_button = pygame.image.load(os.path.join("resources", "cross.png"))
        delete_button = pygame.transform.scale(delete_button, (50, 50))
        selector.blit(delete_button, (80*10-25, 25))
        board.draw(playarea)
        screen.blit(commands, (0, 0))
        screen.blit(playarea, (0, 100))
        screen.blit(selector, (0, 1000))
        pygame.display.flip()
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                exit = True
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_s:
                    board.solve()
            if event.type==pygame.MOUSEBUTTONDOWN:
                if event.button == 1:
                    x, y = event.pos
                    if y < 100:
                        pass
                    elif y < 1000:
                        board.click_at(x, y-100, selected_color)
                        if board.won():
                            print("Well done!")
                            return True
                    else:
                        selected_color = (x + 40) // 80
                        if selected_color == 10:
                            selected_color = -1
    return False


ALL_MODES = ["text", "test", "profile", "generate", "gui"]
MODE="gui"

if len(sys.argv) > 1:
    MODE=sys.argv[1]

if not MODE in ALL_MODES:
    print(f"ERROR: Unknown mode '{MODE}'")
    sys.exit(1)

if MODE == "profile":
    # Profiling
    import cProfile, pstats
    import io
    pr = cProfile.Profile()
    pr.enable()

if __name__ == "__main__":
    if MODE == "text":
        board = SudokuBoard("boards/level1.sud")
        while True:
            print(board)
            print(f"Is valid: {board.is_valid()}\n")
            print(f"Your play (line,column,number) or 'quit'?\n")
            valid = False
            while not valid:
                valid = True
                play = input()
                if play == "quit":
                    break
                values = play.split(",")
                if len(values) != 3:
                    print("** Invalid input **\n")
                    valid = False
                i, j, val = int(values[0]), int(values[1]), values[2]
                if i < 1 or i > 9:
                    print(f"Invalid line {i}, must be between 1 and 9")
                    valid = False
                if j < 1 or j > 9:
                    print(f"Invalid column {j}, must be between 1 and 9")
                    valid = False
                if len(val) > 1 or (val != '.' and (val < "1" or val > "9")):
                    print(f"Invalid value {val}, must be between 1 and 9, or '.'")
                    valid = False
            if play == "quit":
                print("Bye bye!\n")
                break
            i -= 1
            j -= 1
            board.set_cell(i, j, val)
    elif MODE == "profile":
        difficulty = 8
        board = SudokuBoard(filename=f"boards/test.sud", difficulty=difficulty)
    elif MODE == "generate":
        for action in range(LEVELS_PER_ROW*LEVELS_COLUMNS):
            difficulty = min(action//5, 15)
            board = SudokuBoard(filename=f"test_boards/level{action}.sud", difficulty=difficulty)
    elif MODE == "test":
        total_start = time.time()
        for action in range(LEVELS_PER_ROW*LEVELS_COLUMNS):
            difficulty = min(action//5, 15)
            board = SudokuBoard(filename=f"boards/level{action}.sud", difficulty=difficulty)
            start = time.time()
            solutions = board.count_solutions()
            duration = time.time() - start
            plural = "s" if solutions > 1 else ""
            print(f"level{action} has {solutions} solution{plural} ({duration:.2f})")
        total_duration = time.time() - total_start
        print(f"Total time: {total_duration:.2f}")
    else:
        game = Game()
        width, height = 900, 1100
        pygame.display.set_caption("Color sudoku")
        screen = pygame.display.set_mode((width, height))
        action = 0
        while action != -1:
            action = game.menu(screen)
            if action != -1:
                won = playgame(screen, action)
                if won:
                    game.unlock_next(action)
        game.save()
        pygame.quit()

if MODE == "profile":
    # Profiling
    pr.disable()
    s = io.StringIO()
    sortby = 'cumulative'
    ps = pstats.Stats(pr, stream=s).sort_stats(sortby)
    ps.print_stats()
    print(s.getvalue())
