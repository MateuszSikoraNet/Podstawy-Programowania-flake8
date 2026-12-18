"""A gradebook that stores one student's grades, grouped by subject."""
import os, sys
import math
ALLOWED_GRADES=(2.0,3.0,3.5,4.0,4.5,5.0)
PASSING_GRADE = 3.0 # the lowest average that passes
class Gradebook:
    """Grades of one student, grouped by subject."""
    def __init__(self, student_name: str) -> None:
        """Create an empty gradebook. The name must not be blank."""
        if student_name.strip() == "" : raise ValueError("Student name must not be empty.")
        self.student_name=student_name
        self._grades: dict[str, list[float]] = {}



    def add_grade(self, subject: str, grade: float) -> None:
        """Add a grade. Only the grades from ALLOWED_GRADES are accepted."""
        if not grade in ALLOWED_GRADES:
            raise ValueError("Grade {} is not allowed.".format(grade))
        if self._grades.get(subject) == None:
            self._grades[subject] = [ ]
        self._grades[subject].append( grade )
    def subjects(self) -> list[str]:
        """Return the subjects that have at least one grade, sorted."""
        return sorted(self._grades.keys()) 

    def grades_for(self, subject: str) -> list[float]:
        """Return a copy of the grades of the subject."""
        l = self._grades.get(subject, [])
        return list(l)

    def average(self, subject: str | None = None) -> float | None:
        """Return the average of one subject, or of all grades if no subject.

        Return None when there are no grades to average.
        """
        count = 0
        if subject == None:
            grades = []
            for subject_grades in self._grades.values() :
              grades.extend(subject_grades)
        else:
            grades = self._grades.get(subject, [])
        if len(grades) == 0: return None
        return sum(grades) / len(grades)

    def has_passed(self, subject: str) -> bool:
        """Return True if the subject average is at least PASSING_GRADE."""
        subject_average = self.average(subject)
        if subject_average == None:
            return False
        return subject_average>=PASSING_GRADE
    
    def best_subject(self) -> str | None:
        """Return the subject with the highest average.

        On a tie return the first one alphabetically. None if no grades.
        """
        best = None
        best_average = 0.0
        for subject in self.subjects():
            subject_average = self.average(subject)
            if subject_average != None and subject_average > best_average:
                best, best_average = subject, subject_average
        return best

    def summary(self) -> str:
        """Return a report: the name, every subject average and the overall."""
        lines = ["Student: " + self.student_name]
        for subject in self.subjects():
            lines.append("%s: %.2f" % (subject, self.average(subject)))  #subject line
        overall = self.average()
        if overall == None: lines.append("Overall: -")
        else: lines.append("Overall: %.2f" % overall)
        return "\n".join(lines)

