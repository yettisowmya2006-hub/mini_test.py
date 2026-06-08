# 1. Grade calculator (10 min)
# # if, elif
# Write a function get_grade(marks) that takes a score and returns:
# A+ if marks >= 90, A if >= 80, B if >= 70, C if >= 60, D if >= 50, F otherwise.
# Test with: 95, 82, 71, 55, 45. Print the grade for each
# # Expected: 95 → A+ | 82 → A | 71 → B | 55 → D | 45 → F


def get_grade(marks):
    if marks >= 90:
        return "A+"
    elif marks >= 80:
        return "A"
    elif marks >= 70:
        return "B"
    elif marks >= 60:
        return "C"
    elif marks >= 50:
        return "D"
    else:
        return "F"

marks_list = [95, 82, 71, 55, 45]
for marks in marks_list:
    print(marks,get_grade(marks))


  
# 2. Internship eligibility filter [10 min] - and, or, not, in
# A company offers internships with these rules:
# (a) CGPA >= 7.0 AND no active backlogs, OR
# (b) CGPA >= 6.5 AND has at least 3 GitHub projects

def is_eligible(cgpa, backlogs, projects, branch):
    
    eligible = (cgpa >= 7.0 and not backlogs) or (cgpa >= 6.5 and projects >= 3)
    priority = branch in ["CSE", "IT"]

    return eligible, priority

students = [
    (8.2, False, 2, "CSE"),
    (6.8, True, 4, "ECE"),
    (7.5, False, 1, "IT"),
    (6.2, False, 5, "ME")
]

for cgpa, backlogs, projects, branch in students:
    eligible, priority = is_eligible(cgpa, backlogs, projects, branch)
    print(eligible, priority)