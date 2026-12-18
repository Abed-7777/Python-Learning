def average(s_scores):
    totals = 0
    for s in s_scores:
        totals += s
    return totals / len(s_scores)

def main():
    results = {}
    s_dict = {}

    while True:
        student = input("Enter student name: ").capitalize()

        if student in s_dict:
            print("This name is already in the list, try another name.")
            continue  # ← re-asks, doesn't kill the program

        s_scores = []          # fresh list per student
        counts = 0
        while counts < 3:
            score = float(input("Enter score: "))
            s_scores.append(score)
            counts += 1

        s_dict[student] = s_scores   # store AFTER collecting

        ave = average(s_scores)
        results[student] = ave
        states = "PASS" if ave >= 80 else "FAIL"
        print(f"{student} with {ave:.2f} {states}")

        add_student = input("Add another student (y/n): ")
        if add_student.lower() != "y":
            break

    print("=" * 60)
    best = max(results, key=results.get)
    b_states = "PASS" if results[best] >= 80 else "FAIL"
    print(f"Best Student: {best} with {results[best]:.2f} {b_states}")

if __name__ == "__main__":
    main()
