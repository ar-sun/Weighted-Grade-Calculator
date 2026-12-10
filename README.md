# Weighted Grade Calculator
A command-line weighted grade calculator written in Python with built-in input validation, weight normalization, and multi-assignment section averaging (designed for future Google Sheets data integration).

## Features
* **Multi-Assignment Section Averaging:** Calculates section averages from multiple individual assessment scores (e.g., multiple midterms or homework sets).
* **Flexible Weight & Grade Parsing:** Accepts weights in either percentage (30%) or decimal (0.30) formats and enforces valid 0–100 grade bounds.
* **Automatic Weight Normalization:** Detects when entered category weights do not sum to 100% (e.g., mid-quarter progress checks with 20% and 30% completed) and normalizes the final grade accordingly.
* **Duplicate Entry Protection:** Prevents duplicate category names from silently overwriting previously entered sections.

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
- [ ] Make sure that grade weight inputs are consistent with one another (all percentage or all decimals)
- [ ] Define edge-case of 1% on grade weight input in the percentage_cleaner() function
- [ ] Add fractions as an option for grade weight inputs and/or assessments to account for grading that's not out of 100 pts (ex an assessment that's graded 18/20)

### Future Features
- [ ] Include dropped score options for things with more than one assignment (ex dropping the lowest midterm score and excluding it in the average)
- [ ] Reading off of google sheets data (.json)
- [ ] Adding a "What-If" calculator that gives a proposed grade for the remaining sections and assignments based on a target grade
- [ ] Building a pytest file for edge cases

