def ask_for_aves() -> dict[str, float]:
    assignment = float(input("Please enter your assignment average: "))
    midterm = float(input("Please enter your midterm average: "))
    final = float(input("Please enter your final exam score: "))
    activities = float(input("Please enter your activities score: "))
    attendance = float(input("Please enter your attendance score: "))

    grades_ave = {"assignments":assignment,
                    "midterms":midterm,
                    "final":final,
                    "activities":activities,
                    "attendance":attendance}
    return grades_ave

def percentage_cleaner(percent: str) -> float:
    """
    Takes a percentage (ex '30%') and returns the decimal for weighing later
    Written for the ask_for_weight() function
    """
    percent = percent.replace('%', '')
    percent = float(percent)/100

    return percent

def ask_for_weight() -> dict[str, float]:
    print("An example of a percentage input: '30%'")
    assignment = percentage_cleaner(input("Please enter your assignment weight percentage: "))
    midterm = percentage_cleaner(input("Please enter your midterm weight percentage: "))
    final = percentage_cleaner(input("Please enter your final exam weight percentage: "))
    activities = percentage_cleaner(input("Please enter your activities weight percentage: "))
    attendance = percentage_cleaner(input("Please enter your attendance weight percentage: "))

    grades_weight = {"assignments":assignment,
                        "midterms":midterm,
                        "final":final,
                        "activities":activities,
                        "attendance":attendance}

    return grades_weight

def final_grade() -> float:
    grades_ave = ask_for_aves()
    grades_weight = ask_for_weight()

    sections = ["assignments", "midterms", "final", "activities", "attendance"]

    grade = 0

    for section in sections:
        section_ave = grades_ave[section]
        section_weight = grades_weight[section]
        section_grade = section_ave * section_weight
        grade += section_grade

    return grade

if __name__ == "__main__":
    result = final_grade()
    print(f"Your final grade is: {result:.2f}%")
