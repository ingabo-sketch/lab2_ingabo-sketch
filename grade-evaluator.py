import csv
import math
import os
import sys

REQUIRED_FIELDS = ["assignment", "group", "score", "weight"]


def load_csv_data():
    """
    Prompts the user for a filename, checks if it exists,
    and extracts all fields into a list of dictionaries.
    """
    filename = input("Enter the name of the CSV file to process (e.g., grades.csv): ")

    if not os.path.exists(filename):
        print(f"Error: The file '{filename}' was not found.")
        sys.exit(1)

    if os.path.getsize(filename) == 0:
        print(f"Error: The file '{filename}' is empty.")
        sys.exit(1)

    assignments = []

    try:
        with open(filename, mode="r", encoding="utf-8-sig", newline="") as file:
            reader = csv.DictReader(file)

            if not reader.fieldnames:
                print(f"Error: The file '{filename}' has no header row.")
                sys.exit(1)

            fields = [(name or "").strip() for name in reader.fieldnames]
            missing = [name for name in REQUIRED_FIELDS if name not in fields]
            if missing:
                print(
                    "Error: The CSV is missing required column(s): "
                    + ", ".join(missing)
                    + "."
                )
                print("Expected columns: assignment, group, score, weight.")
                sys.exit(1)

            for line_number, row in enumerate(reader, start=2):
                if row is None or all(not (value or "").strip() for value in row.values()):
                    print(f"Warning: Skipping empty row on line {line_number}.")
                    continue

                assignment = (row.get("assignment") or "").strip()
                group = (row.get("group") or "").strip()
                score_text = (row.get("score") or "").strip()
                weight_text = (row.get("weight") or "").strip()

                if not assignment or not group or score_text == "" or weight_text == "":
                    print(
                        f"Error: Line {line_number} is missing a value for "
                        "assignment, group, score, or weight."
                    )
                    sys.exit(1)

                try:
                    score = float(score_text)
                    weight = float(weight_text)
                except ValueError:
                    print(
                        f"Error: Line {line_number} ({assignment}) has a score or "
                        "weight that is not a number."
                    )
                    print(f"  score: '{score_text}', weight: '{weight_text}'.")
                    sys.exit(1)

                assignments.append(
                    {
                        "assignment": assignment,
                        "group": group,
                        "score": score,
                        "weight": weight,
                    }
                )
    except csv.Error as error:
        print(f"Error: Could not read '{filename}' as CSV ({error}).")
        sys.exit(1)
    except OSError as error:
        print(f"Error: Could not open '{filename}' ({error}).")
        sys.exit(1)

    if not assignments:
        print(f"Error: '{filename}' has no assignment rows to evaluate.")
        sys.exit(1)

    return assignments


def validate_scores(data):
    """
    Check that every assignment score is a real percentage from 0 to 100.
    Returns True when every score is valid.
    """
    invalid = []

    for item in data:
        score = item["score"]
        if not math.isfinite(score) or score < 0 or score > 100:
            invalid.append(item)

    if invalid:
        print("Error: Every assignment score must be between 0 and 100.")
        for item in invalid:
            print(f"  - {item['assignment']}: score {item['score']} is outside 0-100.")
        return False

    print(f"Score check passed: all {len(data)} assignment scores are between 0 and 100.")
    return True


def evaluate_grades(data):
    """
    Implement your logic here.
    'data' is a list of dictionaries containing the assignment records.
    """
    print("\n--- Processing Grades ---")

    # a) Check if all scores are percentage based (0-100)
    if not validate_scores(data):
        return

    # TODO: b) Validate total weights (Total=100, Summative=40, Formative=60)
    # TODO: c) Calculate the Final Grade and GPA
    # TODO: d) Determine Pass/Fail status (>= 50% in BOTH categories)
    # TODO: e) Check for failed formative assignments (< 50%)
    #          and determine which one(s) have the highest weight for resubmission.
    # TODO: f) Print the final decision (PASSED / FAILED) and resubmission options


if __name__ == "__main__":
    course_data = load_csv_data()
    evaluate_grades(course_data)
