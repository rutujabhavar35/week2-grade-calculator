"""
Name: Rutuja Bhavar
Project: Student Grade Calculator

Description:
This program collects student marks for three subjects,
calculates averages, assigns grades, displays class
statistics, allows searching for students, and saves
results to a file.
"""

# -------------------------------
# Grade Function
# -------------------------------

def calculate_grade(avg):
    if avg >= 90:
        return "A", "Excellent! Keep up the great work!"
    elif avg >= 80:
        return "B", "Very Good! You're doing well."
    elif avg >= 70:
        return "C", "Good. Room for improvement."
    elif avg >= 60:
        return "D", "Needs Improvement. Study more."
    else:
        return "F", "Failed. Please seek help from teacher."


# -------------------------------
# Input Validation
# -------------------------------

def get_valid_mark(subject):
    while True:
        try:
            mark = float(input(f"{subject}: "))
            if 0 <= mark <= 100:
                return mark
            else:
                print("Marks must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")


# -------------------------------
# Display Results
# -------------------------------

def display_results(names, results):
    print("\n" + "=" * 75)
    print("STUDENT RESULTS")
    print("=" * 75)
    print(f"{'Name':<15}{'Average':<12}{'Grade':<8}Comment")
    print("-" * 75)

    for i in range(len(names)):
        print(f"{names[i]:<15}{results[i]['average']:<12.2f}{results[i]['grade']:<8}{results[i]['comment']}")

    averages = [r["average"] for r in results]

    class_avg = sum(averages) / len(averages)
    highest = max(averages)
    lowest = min(averages)

    high_index = averages.index(highest)
    low_index = averages.index(lowest)

    print("\n" + "=" * 75)
    print("CLASS STATISTICS")
    print("=" * 75)

    print(f"Total Students : {len(names)}")
    print(f"Class Average  : {class_avg:.2f}")
    print(f"Highest Average: {highest:.2f} ({names[high_index]})")
    print(f"Lowest Average : {lowest:.2f} ({names[low_index]})")


# -------------------------------
# Search Student
# -------------------------------

def search_student(names, results):
    search = input("\nEnter student name to search: ")

    found = False

    for i in range(len(names)):
        if names[i].lower() == search.lower():
            print("\nStudent Found")
            print("-------------------------")
            print("Name :", names[i])
            print("Average :", round(results[i]["average"], 2))
            print("Grade :", results[i]["grade"])
            print("Comment :", results[i]["comment"])
            found = True
            break

    if not found:
        print("Student not found.")


# -------------------------------
# Save Results
# -------------------------------

def save_results(names, results):
    with open("results.txt", "w") as file:

        file.write("STUDENT RESULTS\n")
        file.write("=" * 60 + "\n")

        for i in range(len(names)):
            file.write(f"Name: {names[i]}\n")
            file.write(f"Average: {results[i]['average']:.2f}\n")
            file.write(f"Grade: {results[i]['grade']}\n")
            file.write(f"Comment: {results[i]['comment']}\n")
            file.write("-" * 60 + "\n")

    print("\nResults saved successfully to results.txt")


# -------------------------------
# Main Program
# -------------------------------

def main():

    print("=" * 60)
    print("        STUDENT GRADE CALCULATOR")
    print("=" * 60)

    while True:
        try:
            students = int(input("Enter number of students: "))

            if students > 0:
                break
            else:
                print("Please enter a positive number.")

        except ValueError:
            print("Invalid input.")

    names = []
    marks = []
    results = []

    for i in range(students):

        print(f"\nStudent {i+1}")

        name = input("Enter name: ")

        while name.strip() == "":
            print("Name cannot be empty.")
            name = input("Enter name: ")

        names.append(name)

        print("Enter marks")

        math = get_valid_mark("Math")
        science = get_valid_mark("Science")
        english = get_valid_mark("English")

        marks.append([math, science, english])

        average = (math + science + english) / 3

        grade, comment = calculate_grade(average)

        results.append({
            "average": average,
            "grade": grade,
            "comment": comment
        })

    while True:

        print("\n")
        print("=" * 50)
        print("MENU")
        print("=" * 50)
        print("1. Display Results")
        print("2. Search Student")
        print("3. Save Results")
        print("4. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            display_results(names, results)

        elif choice == "2":
            search_student(names, results)

        elif choice == "3":
            save_results(names, results)

        elif choice == "4":
            print("Thank you for using the Grade Calculator.")
            break

        else:
            print("Invalid choice.")


# -------------------------------
# Start Program
# -------------------------------

if __name__ == "__main__":
    main()