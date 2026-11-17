import csv
import math
import os
import sys

REQUIRED_FIELDS = ["assignment", "group", "score", "weight"]


def load_csv_data():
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


def validate_weights(data):
    formative = 0.0
    summative = 0.0

    for item in data:
        weight = item["weight"]
        group = item["group"]

        if not math.isfinite(weight) or weight <= 0:
            print(f"Error: {item['assignment']} has an invalid weight ({weight:g}).")
            print("Each weight must be a number greater than 0.")
            return False

        if group == "Formative":
            formative += weight
        elif group == "Summative":
            summative += weight
        else:
            print(f"Error: {item['assignment']} has an unknown group '{group}'.")
            print("Use Formative or Summative.")
            return False

    total = formative + summative
    formative_ok = math.isclose(formative, 60, abs_tol=1e-6)
    summative_ok = math.isclose(summative, 40, abs_tol=1e-6)
    total_ok = math.isclose(total, 100, abs_tol=1e-6)

    if formative_ok and summative_ok and total_ok:
        print("Weight check passed: formative 60, summative 40, total 100.")
        return True

    print("Error: Assignment weights are not valid.")
    print(f"  Formative total: {formative:g} (expected 60).")
    print(f"  Summative total: {summative:g} (expected 40).")
    print(f"  Overall total: {total:g} (expected 100).")
    return False


def evaluate_grades(data):
    print("\n--- Processing Grades ---")

    if not validate_scores(data):
        return

    if not validate_weights(data):
        return


if __name__ == "__main__":
    course_data = load_csv_data()
    evaluate_grades(course_data)
