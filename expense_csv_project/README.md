# Expense Tracker (Week 1)

A beginner-friendly Python command-line program that reads expenses from a CSV file and displays useful summaries.

## Project structure

```text
expense_csv_project/
├── main.py
├── README.md
└── data/
    └── expenses.csv
```

## Requirements

- Python 3.8 or newer
- No third-party packages are needed. The program uses Python's built-in `csv` and `pathlib` modules.

## Run the program

Open a terminal in this project folder and run:

```bash
python main.py
```

If your system uses `python3`, run `python3 main.py` instead.

## Menu options

1. Show all expenses
2. Show totals by category
3. Show the biggest expense
4. Quit

The CSV file must have the columns `date,category,description,amount`. Amounts should be numeric.

## What the code practises

- Safe file handling with `with open(...)`
- Reading CSV rows with `csv.DictReader`
- Converting amounts to `float`
- Reusable functions, loops, dictionaries, and f-string formatting
- Basic handling of missing files and invalid amounts

## GitHub

Create a repository on GitHub, then run these commands from this folder:

```bash
git init
git add .
git commit -m "Complete Week 1 expense tracker"
git branch -M main
git remote add origin YOUR_GITHUB_REPOSITORY_URL
git push -u origin main
```

Replace `YOUR_GITHUB_REPOSITORY_URL` with the URL of your own GitHub repository.
