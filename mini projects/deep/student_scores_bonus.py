def average(s_scores):
    return sum(s_scores) / len(s_scores)

def read_score(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("That's not a number. Try again.")

def main():
    results = {}
    s_dict = {}

    while True:
        student = input("Enter student name: ").capitalize()
        if student in s_dict:
            print("This name is already in the list, try another name.")
            continue

        s_scores = [read_score(f"Enter score {i+1}/3: ") for i in range(3)]
        s_dict[student] = s_scores

        ave = average(s_scores)
        results[student] = ave
        states = "PASS" if ave >= 80 else "FAIL"
        print(f"{student} with {ave:.2f} {states}")

        if input("Add another student (y/n): ").lower() != "y":
            break

    print("=" * 60)
    best = max(results, key=results.get)
    b_states = "PASS" if results[best] >= 80 else "FAIL"
    print(f"Best Student: {best} with {results[best]:.2f} {b_states}")

if __name__ == "__main__":
    main()
