# Sudoku CSP Solver

Hi, I am Minahil, and this is my Artificial Intelligence assignment project.

In this project, I have implemented a Sudoku solver using the concept of Constraint Satisfaction Problem (CSP). The program is able to solve different Sudoku puzzles using AI techniques like backtracking, forward checking, and AC-3 algorithm.

---

## What this project does

This program takes a Sudoku puzzle as input and solves it automatically.  
It works by trying possible values and removing invalid choices step by step until the puzzle is solved.

---

## Techniques used

- Backtracking Search  
- Forward Checking  
- AC-3 (Arc Consistency Algorithm)

---

## How it works (simple explanation)

- First, the program reads the Sudoku board from a text file.
- Then it assigns possible values (1–9) to empty cells.
- It checks constraints like rows, columns, and 3x3 grids.
- If a value doesn’t work, it goes back (backtracking) and tries another value.
- It keeps doing this until the whole board is solved.

---

## Input format

Each input file should contain:
- 9 lines
- Each line has 9 digits
- 0 is used for empty cells

Example:
004030050
609400000
005100489
000060930
300807002
026040000
453009600
000004705
090050200

---

## How to run

Make sure all files are in the same folder:

- sudoku.py  
- easy.txt  
- medium.txt  
- hard.txt  
- veryhard.txt  

Then run:
q3.py

---

## Output

The program shows:
- Solved Sudoku grid
- Number of backtracking calls
- Number of failures during solving
---

## Files in this project

- sudoku.py (main code)
- easy.txt
- medium.txt
- hard.txt
- veryhard.txt

---

## Author

Minahil Riaz  
BS Computer Science  
FAST NUCES

---

## Note

This project was made for an AI assignment and I used AI tools only for understanding and improving my logic
