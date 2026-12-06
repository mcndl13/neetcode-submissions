class Solution:
    def countStudents(self, students: List[int], sandwiches: List[int]) -> int:

        count_denied = 0

        while count_denied != len(students):

            if students[0] == sandwiches[0]:
                students.pop(0)
                sandwiches.pop(0)
                count_denied *= 0
            else:
                preference = students.pop(0)
                students.append(preference)
                count_denied += 1

        return len(students)