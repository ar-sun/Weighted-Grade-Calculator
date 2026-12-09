# Weighted Grade Calculator
Weighted grade calculator written in Python, meant to use Google Sheets data in the future instead of user input.
This calculator takes in the averages for each section as well as the weight of each section to give a final grade.

## Features
* Takes in averages for each section of grading (assignments, finals, etc)
* Takes in weight (in percentage) of each section of grading and parses the format to convert percentage to decimal equivalent
* Calculates and outputs the final grade based on the averages of each section and their section weight

## How to Run
1. Make sure you have **Python 3** installed on your computer (no external libraries required).
2. Download or clone this repository to your machine.
3. Open your terminal in the project folder and run:
   ```bash
   python weighted_total.py
   ```
4. Follow the on-screen prompts to enter your section averages and weight percentages (e.g., '30%').

## Future Plans
### Short-Term Improvements
- [x] Add input validation to adjust grade weights to 100% if it doesn't academically add up to that (ex input of only 20% and 30%)
- [x] Prevent duplicate section names from existing and overwriting earlier entries
- [x] Verifying grade inputs for assignments between 0-100 to prevent errors
- [x] Letting grade weight inputs be flexible as percentages or decimal inputs (ex 30% or .30 as both valid inputs)
- [ ] Make sure that grade weight inputs are consistent with one another (all percentage or all decimals)
- [ ] Add fractions as an option for grade weight inputs and/or assessments to account for grading that's not out of 100 pts

### Future Features
- [x] Calculate averages of each section based on number of inputs (ex input # of midterms and each score, then output midterm average)
- [ ] Include dropped score options for things with more than one assignment (ex dropping the lowest midterm score and excluding it in the average)
- [ ] Reading off of google sheets data (.json)
- [ ] Adding a "What-If" calculator that gives a proposed grade for the remaining sections and assignments based on a target grade
- [ ] Building a pytest file for edge cases

