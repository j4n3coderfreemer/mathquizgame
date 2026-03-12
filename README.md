# Mathematics Quiz Program

## 1. Project Overview

This repository contains a console-based mathematics quiz program implemented in Python. The objective of the system is to simulate an interactive arithmetic practice environment where questions are generated dynamically and answers are evaluated immediately.

The program follows a deterministic algorithmic sequence consisting of five primary phases:

1. Generate expression
2. Display question
3. Receive input
4. Verify correctness
5. Update score

This sequence is executed inside the central game loop located in `play_game()`.

The program employs a controlled loop defined as:

```python
for i in range(1, TOTAL_QUESTIONS + 1)
```

Each iteration represents one quiz round. Through this bounded iteration, the system guarantees a fixed maximum number of questions while maintaining predictable program flow and structural clarity.

---

## 2. Random Expression Generation

Mathematical questions are produced through controlled pseudo-random generation. Within the function `generate_expression()`, the program constructs three integers using the command:

```python
random.randint(0, 70)
```

These values are stored as variables `a`, `b`, and `c`.

A list named `operations` contains several arithmetic templates represented as formatted strings such as:

```python
f"{a} + {b}"
f"{a} + {b} - {c}"
```

The program then selects one template randomly using:

```python
random.choice(operations)
```

After selecting an expression template, the program calculates its numerical result using the built-in evaluation function:

```python
eval(expr)
```

This function converts the textual arithmetic representation into a concrete integer value. The function then returns both elements: the visible expression and the internally verified correct answer.

---

## 3. Choice Generation Algorithm

After the correct answer is computed, the system constructs multiple candidate options for the player inside the function `generate_choices(correct)`.

The algorithm defines a small set of deviations around the correct answer:

```python
offsets = [-4, 0, 4, 8]
```

A new list of options is generated through list comprehension:

```python
choices = [correct + x for x in offsets]
```

This produces four potential answers: one exact solution and three nearby alternatives.

To prevent answer memorization patterns, the list is randomized using:

```python
random.shuffle(choices)
```

Finally, the program determines which element in the shuffled list is correct:

```python
correct_index = choices.index(correct)
```

> **Note:** The variable `correct` originates from `answer = eval(expr)`. That value is passed to `generate_choices(correct)`, used to build the choices list, and later rediscovered through `choices.index(correct)`.

---

## 4. Determining the Correct Option

Once the list of answer choices is shuffled, the system identifies the exact location of the true solution using:

```python
correct_index = choices.index(correct)
```

The `index()` method performs a linear search through the list to locate the first element equal to the correct answer. The returned integer represents the positional index of the valid solution.

By storing this index value, the program establishes a reference that remains valid even after the list order changes. This stored index later enables the system to determine whether the selected option corresponds to the correct mathematical result.

---

## 5. User Input Handling and Enumerate Mechanics

The program displays answer choices using the following loop:

```python
for idx, value in enumerate(choices):
    print(f"{letters[idx]}. {value}")
```

The function `enumerate()` yields ordered pairs consisting of an index and the corresponding element from a sequence.

- `idx` — the numeric position in the list
- `value` — the answer value stored at that position

The list `letters = ["A", "B", "C", "D"]` provides human-readable labels. This produces formatted output such as:

```
A. 14
B. 19
C. 23
D. 18
```

---

## 6. Answer Verification and Scoring Logic

Once options are displayed, the program requests user input:

```python
answer = input("Your answer (A/B/C/D): ").upper()
```

The `.upper()` method ensures that both `"a"` and `"A"` are treated identically.

Validation occurs through:

```python
if answer not in letters:
```

If the input is invalid, the program prints an error message and ends the round.

If the input is valid, it compares the chosen option against the correct index:

```python
if letters.index(answer) == correct_index:
```

If true, the score increases:

```python
score += POINT_PER_QUESTION
```

Otherwise, the correct answer is displayed and the game session ends.

---

## 7. Persistent High Score Storage

The program stores the highest score across multiple sessions using the file system.

The function `load_hiscore()` first checks whether the score file exists:

```python
os.path.exists(HISCORE_FILE)
```

If the file does not exist, it is created using a context manager:

```python
with open(HISCORE_FILE, "w") as f
```

When a new high score is achieved, `save_hiscore(score)` writes it to the file:

```python
f.write(str(score))
```

Because text files store characters rather than numeric objects, the score must first be converted into a string before writing.

---

## 8. Program Architecture and Control Flow

The entire program is coordinated through the `main()` function, which acts as the central controller. It runs inside an infinite loop:

```python
while True:
```

Inside this loop, the program displays a menu with the following options:

1. Play the quiz
2. View the Hall of Fame
3. Read game information
4. Quit the program

Conditional statements route the program to the correct function:

```python
if choice == "1":
    play_game()
```

This modular architecture separates responsibilities into distinct functions, making the program easier to understand, maintain, and extend.

---

## 9. Algorithm Flow Diagram

The internal logic follows a sequential data pipeline:

```
generate_expression()
        │
        ▼
expr (string expression)
        │
        ▼
correct = eval(expr)
        │
        ▼
generate_choices(correct)
        │
        ▼
choices list
        │
        ▼
random.shuffle(choices)
        │
        ▼
correct_index = choices.index(correct)
        │
        ▼
compare with user input
```

The string expression `expr` is created randomly, then evaluated with `eval()` to obtain the numeric answer. That value generates the choices list. After shuffling, `correct_index` tracks where the answer moved. This index is then compared against the player's chosen option.

---

## 10. Complexity Analysis

The computational complexity of the program remains very small because it operates on fixed-size data structures.

| Function | Complexity | Reason |
|---|---|---|
| `generate_expression()` | O(1) | Fixed number of operations |
| `eval(expr)` | O(1) | Tiny expression length |
| `[correct + x for x in offsets]` | O(n), n=4 | Effectively constant |
| `random.shuffle(choices)` | O(n), n=4 | Effectively constant |
| `choices.index(correct)` | O(n), n=4 | Effectively constant |

Because `n = 4` is always constant, the real runtime per question is constant. Therefore the total complexity for the entire game is:

```
O(q)   where q = number of quiz questions
```

---

## 11. UML Model — Math Quiz Game (MH10.TX3850)

The UML diagram illustrates the complete data flow of the program across five interconnected stages: **expression generation → choice building → display → user input → verification**.

The **Data Flow** moves linearly: `expr → correct → choices → correct_index → user input → score/hiscore`.

The **Sequence Diagram** traces one full question cycle: `Game` calls `generate_expression()`, receives `(expr, correct)`, then calls `generate_choices(correct)`, receives `(choices, correct_index)`, displays options via `enumerate()`, collects `input A/B/C/D`, validates the answer, and finally updates the score or ends the session.

The **Class Diagram** organizes the program into four responsibilities: `MathQuizGame` controls overall flow, `QuestionEngine` handles expression and choice generation, `ScoreManager` manages file-based high score persistence, and `UIHandler` manages display and input. Supporting structures include the `Enum Letters {A, B, C, D}` and a fixed-size `List[int] choices` of size 4 alongside `int correct_index`.
<img width="1536" height="1024" alt="image" src="https://github.com/user-attachments/assets/16c62d1d-4974-4168-91ee-6db8c4b7d4b5" />
