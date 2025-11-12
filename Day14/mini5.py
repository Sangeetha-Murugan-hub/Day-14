import csv
import os

# File name
FILE_NAME = "scores.csv"

def add_score():
    """Add a student's quiz score to the CSV file."""
    name = input("Enter Student Name: ").strip()
    subject = input("Enter Subject: ").strip()
    score = input("Enter Score: ").strip()

    # Create the file with headers if it doesn't exist
    file_exists = os.path.isfile(FILE_NAME)
    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Name", "Subject", "Score"])
        writer.writerow([name, subject, score])

    print("✅ Score added successfully!\n")


def view_scores():
    """Display all stored quiz scores."""
    if not os.path.isfile(FILE_NAME):
        print("No scores found! Please add some first.\n")
        return

    print("\n--- All Quiz Scores ---")
    with open(FILE_NAME, "r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))
    print()


def search_score():
    """Search for a student's scores by name."""
    if not os.path.isfile(FILE_NAME):
        print("No scores found! Please add some first.\n")
        return

    name_to_search = input("Enter student name to search: ").strip().lower()
    found = False

    with open(FILE_NAME, "r") as file:
        reader = csv.DictReader(file)
        print(f"\n--- Scores for {name_to_search.title()} ---")
        for row in reader:
            if row["Name"].lower() == name_to_search:
                print(f"Subject: {row['Subject']} | Score: {row['Score']}")
                found = True

    if not found:
        print("No records found for this student.\n")
    else:
        print()


def main():
    """Main menu for the Quiz Score Manager."""
    while True:
        print("===== QUIZ SCORE MANAGER =====")
        print("1. Add Quiz Score")
        print("2. View All Scores")
        print("3. Search Student Score")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        if choice == '1':
            add_score()
        elif choice == '2':
            view_scores()
        elif choice == '3':
            search_score()
        elif choice == '4':
            print("Thank you for using Quiz Score Manager! 👋")
            break
        else:
            print("Invalid choice! Please enter 1-4.\n")


if __name__ == "__main__":
    main()
