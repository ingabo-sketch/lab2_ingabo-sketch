# Lab 2: ALU Transcript Generator

GitHub username: ingabo-sketch

This program reads `grades.csv` and prints the final grade, GPA, pass or fail, and which formative assignment can be resubmitted.

## Files

- `grade-evaluator.py` reads the CSV and prints the result
- `grades.csv` holds the assignment name, group, score, and weight
- `organizer.sh` moves the current CSV into `archive/` and writes `organizer.log`

## Run the grade evaluator

From this folder:

```bash
python3 grade-evaluator.py
```

When it asks for a file, enter `grades.csv`.

## Run the organizer

```bash
bash organizer.sh
```

The script creates `archive/` if it is missing, moves `grades.csv` to a name like `archive/grades_20251105-170000.csv`, creates a new empty `grades.csv`, and appends one line to `organizer.log`. Each run adds another line.

## Rules used

- Every score must be from 0 to 100.
- Formative weights must add up to 60. Summative weights must add up to 40. The total must be 100.
- Final grade is the weighted total of the scores. GPA = (final grade / 100) x 5.0.
- The student passes only with at least 50% in formative and at least 50% in summative.
- A formative assignment under 50% can be resubmitted. If more than one failed formative shares the highest weight, all of them are listed.
