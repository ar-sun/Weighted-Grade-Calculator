def find_ave_for_section() -> float:
    """
    Returns the average of n number of tests after taking in
        how many tests there are (n) and what each test score was
    """
    tests = int(input("How many assessments are in this section: "))

    sum = 0
    for i in range(tests):
        score = float(input(f"How much did you score on test {i+1}: "))
        while score < 0 or score > 100:
            score = float(input("This score exceeds the 0-100 limit. Please enter a valid score: "))
        sum += score

    average = sum/tests
    return average

def ask_for_aves() -> dict[str, float]:
    sections = int(input("How many grade sections does your class have: "))

    grades_ave = {}

    for i in range(sections):
        title = input("What is the name of your section: ")
        while title in grades_ave.keys():
            title = input("You've already inputted this name. Please enter a different name: ")
        average = find_ave_for_section()
        grades_ave[title] = average

    return grades_ave

def percentage_cleaner(percent: str) -> float:
    """
    Takes a percentage (ex '30%') and returns the decimal for weighing later
    Written for the ask_for_weight() function

    If number is over 1 (like 2%) then it returns .02
        else if number is under 1 then it returns it in decimal form
    """
    percent = float(percent.replace('%', ''))

    if percent >= 1:
        percent = percent/100

    return percent

def adjust_weight(pre_weight: dict[str, float]) -> dict[str, float]:
    total = 0.0
    adjusted_weight = {}
    for section in pre_weight:
        total += pre_weight[section]

    for section in pre_weight:
        adjusted_weight[section] = pre_weight[section]/total

    return adjusted_weight

def ask_for_weight(grades_ave: dict[str, float]) -> dict[str, float]:
    """
    Takes the grades_ave dictionary and asks for weights for each section (key)
    """

    print("An example of a percentage input: '30%' or '.3'")

    sections = grades_ave.keys()

    grades_weight = {}
    for title in sections:
        weight = percentage_cleaner(input(f"What is the weight percentage of the {title} section? "))
        while weight < 0:
            # this only checks if weight < 0, but takes both decimal and percentage
            weight = percentage_cleaner(input(f"You entered a negative value. Please enter a positive weight percentage for the {title} section: "))

        grades_weight[title] = weight

    return adjust_weight(grades_weight)

def final_grade() -> float:
    grades_ave = ask_for_aves()
    grades_weight = ask_for_weight(grades_ave)
    sections = grades_ave.keys()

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
