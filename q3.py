import copy

class Sudoku:
    def __init__(self, file):
        self.board = []
        self.load(file)

        # required counters
        self.calls = 0
        self.fails = 0

        # domains for each cell
        self.domains = {}
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    self.domains[(i, j)] = [1,2,3,4,5,6,7,8,9]
                else:
                    self.domains[(i, j)] = [self.board[i][j]]

    def load(self, file):
        f = open(file, 'r')
        for line in f:
            row = []
            for ch in line.strip():
                row.append(int(ch))
            self.board.append(row)
        f.close()

    # get all related cells (row, col, box)
    def neighbors(self, r, c):
        n = set()

        for i in range(9):
            n.add((r, i))
            n.add((i, c))

        br = (r // 3) * 3
        bc = (c // 3) * 3

        for i in range(br, br+3):
            for j in range(bc, bc+3):
                n.add((i, j))

        n.remove((r, c))
        return n

    # AC3 (kept simple)
    def ac3(self, dom):
        queue = []

        for cell in dom:
            for nb in self.neighbors(cell[0], cell[1]):
                queue.append((cell, nb))

        while queue:
            c1, c2 = queue.pop(0)

            if self.revise(dom, c1, c2):
                if len(dom[c1]) == 0:
                    return False

                for nb in self.neighbors(c1[0], c1[1]):
                    if nb != c2:
                        queue.append((nb, c1))
        return True

    def revise(self, dom, c1, c2):
        changed = False

        # if neighbor has fixed value, remove it
        if len(dom[c2]) == 1:
            val = dom[c2][0]

            if val in dom[c1]:
                dom[c1].remove(val)
                changed = True

        return changed

    # simple check before placing value
    def valid(self, r, c, val):
        for nr, nc in self.neighbors(r, c):
            if self.board[nr][nc] == val:
                return False
        return True

    # forward checking
    def forward(self, dom, cell, val):
        new_dom = copy.deepcopy(dom)

        for nb in self.neighbors(cell[0], cell[1]):
            if val in new_dom[nb]:
                new_dom[nb].remove(val)

                if len(new_dom[nb]) == 0:
                    return None

        return new_dom

    def find_empty(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return (i, j)
        return None

    def solve_bt(self, dom):
        self.calls += 1

        empty = self.find_empty()
        if empty is None:
            return True

        r, c = empty

        # try all values
        for v in dom[(r, c)]:
            if self.valid(r, c, v):
                self.board[r][c] = v

                # forward check
                new_dom = self.forward(dom, (r, c), v)

                if new_dom is not None:
                    # run AC3 after assignment
                    if self.ac3(new_dom):
                        if self.solve_bt(new_dom):
                            return True

                # undo
                self.board[r][c] = 0

        self.fails += 1
        return False

    def solve(self):
        # initial pruning
        self.ac3(self.domains)
        return self.solve_bt(self.domains)

    def show(self):
        for r in self.board:
            print(" ".join(map(str, r)))


# run for all files
files = ["easy.txt", "medium.txt", "hard.txt", "veryhard.txt"]

for f in files:
    print("\nFile:", f)

    s = Sudoku(f)

    if s.solve():
        s.show()
        print("Calls:", s.calls)
        print("Failures:", s.fails)
    else:
        print("No solution")