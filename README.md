# MiniML Compiler

**Course:** BU-CSC 403 Compiler Construction
**Group:** 2
**Project:** Design and Implementation of a Mini Domain-Specific Compiler for Machine Learning Using Python Code Generation

---

## What this project is

MiniML is a small domain-specific language (DSL) for describing simple machine learning workflows. This project is the compiler that translates a MiniML program into executable Python code that uses scikit-learn, pandas, and NumPy.

A MiniML program looks like this:

```
START
DATA "students.csv"
FEATURES attendance, reading_hours
TARGET performance
MODEL DECISION_TREE
TRAIN
PREDICT
EVALUATE
END
```

The compiler takes that file and produces a full Python program that loads the CSV, trains a Decision Tree classifier, makes predictions, and prints the accuracy.

---

## Requirements

- Python 3.9 or later
- The following Python libraries:

```
pip install pandas scikit-learn numpy
```

---

## How to run it

### Option 1: Compile a MiniML file only (produces a Python file)

```
py main.py example.miniml
```

This reads `example.miniml`, runs it through all 8 compiler phases, and writes the generated Python to `generated_program.py`. It does NOT run that file.

### Option 2: Compile AND execute in one shot

```
py main.py example.miniml --run
```

This compiles the file, then runs the generated Python and prints the accuracy.

### Option 3: Run the full test suite

```
py run_tests.py
```

Runs all 6 test MiniML files from the brief and reports how many passed.

### Option 4: Run the already-generated program directly

If `generated_program.py` already exists from a previous compilation, you can just run it:

```
py generated_program.py
```

---

## How the compiler works (quick tour)

The compiler is a linear pipeline. Each file in the project is one stage:

| Stage | File | What it does |
|---|---|---|
| 1 | (source) | The `.miniml` file written by the user |
| 2 | `lexer.py` | Splits the source into tokens |
| 3 | `parser.py` | Checks grammar, builds an Abstract Syntax Tree |
| 4 | `semantic.py` + `symbol_table.py` | Checks that the program makes sense |
| 5 | `ir_generator.py` | Converts the AST into Intermediate Representation |
| 6 | `optimizer.py` | Removes redundant instructions |
| 7 | `code_generator.py` | Writes the final Python program |
| 8 | `executor.py` + `errors.py` | Runs the generated program and handles errors |

The glue file `main.py` ties them all together.

---

## IMPORTANT: Common misconceptions

### Misconception 1: "The compiler loads the CSV file"

**No.** The compiler NEVER opens or reads the CSV. It only takes the filename as a text string from the MiniML source and writes `pd.read_csv("yourfile.csv")` into the generated Python file.

The CSV is only actually loaded when you RUN the generated Python program. That is why a missing CSV produces a **runtime error** (not a compile error).

**Compile time:** compiler writes the filename into the output.
**Run time:** Python tries to open the file.

### Misconception 2: "generated_program.py is the main program and stays around"

**No.** `generated_program.py` is a disposable output file. Every time you compile any MiniML file, it gets **overwritten** with brand new code.

So if you compile `test6_missing_csv.miniml` (which points to a file that does not exist), then your `generated_program.py` will now point to that missing file and will fail until you compile a valid MiniML file again.

### Misconception 3: "I can just rerun the executor to get the good program back"

**No.** The executor just runs whatever is currently in `generated_program.py`. If the current contents were written from a bad MiniML file, running the executor will keep failing until you recompile from a good MiniML file.

To "restore" a working program: recompile a valid MiniML file.

### Misconception 4: "Editing main.py changes what the program does"

**No.** `main.py` is the compiler, not the program being compiled. If you want to change what the compiled program does, you edit the `.miniml` source file, then recompile.

### Misconception 5: "The compiler checks if my CSV columns exist"

**No, not at compile time.** The compiler only checks that:
- The feature names are not duplicated
- The target name is different from the feature names
- The model name is supported

Whether the CSV actually has columns named `attendance`, `reading_hours`, or `performance` is only discovered when the generated Python runs and pandas tries to access those columns.

### Misconception 6: "I can run executor.py directly to run the compiled program"

**No.** `executor.py` is a module, not a standalone script. It only defines the `execute()` function. Running `py executor.py` by itself does nothing visible, Python just loads the file, defines the function, and exits.

The executor is used **by** `main.py` when you pass the `--run` flag. main.py imports `execute()` and calls it with the generated file's path.

If you want to run the compiled program directly, do one of these instead:
- `py generated_program.py` (run the output file with Python directly)
- `py main.py example.miniml --run` (compile + run in one command, uses executor internally)

---

## File structure

```
Compiler/
├── lexer.py              Stage 2: Lexical Analysis
├── parser.py             Stage 3: Syntax Analysis
├── symbol_table.py       Supporting module
├── semantic.py           Stage 4: Semantic Analysis
├── ir_generator.py       Stage 5: Intermediate Code Generation
├── optimizer.py          Stage 6: Code Optimisation
├── code_generator.py     Stage 7: Python Code Generation
├── executor.py           Stage 8a: Program Execution
├── errors.py             Stage 8b: Error Handling
├── main.py               Driver (ties all 8 stages together)
├── make_csv.py           Helper script to generate a sample students.csv
├── run_tests.py          Runs the 6 required test cases
├── example.miniml        A sample MiniML program
├── sample/
│   └── students.csv      Sample dataset (500 rows)
└── tests/
    ├── test1_valid.miniml
    ├── test2_missing_start.miniml
    ├── test3_target_is_feature.miniml
    ├── test4_bad_model.miniml
    ├── test5_valid_execution.miniml
    └── test6_missing_csv.miniml
```

---

## Quick start for your first run

1. Open a terminal in this folder.
2. Make sure dependencies are installed: `pip install pandas scikit-learn numpy`
3. (Optional) Generate a fresh sample CSV: `py make_csv.py`
4. Compile and run the sample: `py main.py example.miniml --run`
5. You should see something like `Accuracy: 0.9740`.

If that works, try the full test suite: `py run_tests.py`. Expect `6/6 tests passed`.

---

## What the 8 compiler phases are (summary)

1. **Source code** - the `.miniml` input file
2. **Lexical analysis** - breaks source into tokens
3. **Syntax analysis** - builds an Abstract Syntax Tree, enforces grammar
4. **Semantic analysis** - checks the program makes sense
5. **Intermediate code generation** - converts AST into simple IR instructions
6. **Code optimisation** - removes redundant instructions
7. **Target code generation** - writes the final Python code
8. **Program execution and error handling** - runs the generated program, reports errors clearly
