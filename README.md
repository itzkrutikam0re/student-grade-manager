# Student Grade Manager

A beginner-friendly, menu-driven Python application for managing student grades.
It demonstrates functions, lists, dictionaries, loops, input validation, and
in-place modification of collections.

## Features

- Add a student using a unique student ID.
- Add grades to an existing student.
- Update an existing grade by its position in the student's grade list.
- Calculate an individual student's average.
- Display all students, grades, and averages.
- Validate student IDs and numeric grades (grades must be between 0 and 100).
- Keep running until the user chooses **Exit**.

## Requirements

- Python 3.8 or newer
- No third-party packages required

## Project structure

```text
student-grade-manager/
├── main.py
├── README.md
└── .gitignore
```

## Run locally

1. Clone the repository:

   ```bash
   git clone https://github.com/itzkrutikam0re/student-grade-manager.git
   ```

2. Move into the project directory:

   ```bash
   cd student-grade-manager
   ```

3. Run the program:

   ```bash
   python main.py
   ```

   On some systems, use `python3 main.py`.

## Menu

```text
1. Add student
2. Add grade
3. Update grade
4. Calculate student average
5. Display all records
6. Exit
```

## Example data structure

Student records are stored in a dictionary. Each key is a student ID and each
value is a list of grades:

```python
students = {
    "S101": [85.0, 90.0, 95.0],
    "S102": [76.0, 82.0]
}
```

The dictionary is created in `main()` and passed to each operation function.
Functions update the same dictionary in place; no global data variable is used.

## Concepts demonstrated

- **Dictionary:** maps student IDs to grade lists.
- **List:** stores multiple grades for each student.
- **Functions:** separates each operation into a reusable function.
- **Loops and conditionals:** power the menu and input decisions.
- **Exception handling:** handles non-numeric grade input.
- **Validation:** checks missing IDs, duplicate IDs, empty IDs, and grade ranges.

## Current limitation

Records are stored in memory and are cleared when the program exits. File or
database persistence can be added as a future enhancement.

## License

This project is available for educational use. Add a license file if you plan
to distribute it under a specific open-source license.
