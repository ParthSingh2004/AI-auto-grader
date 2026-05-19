class AnalyticsService:

    def calculate_student_result(self, submissions):
        """
        submissions = list of dicts:
        [
            {"subject": "Math", "marks": 45, "max_marks": 50},
            ...
        ]
        """

        total_marks = 0
        total_max = 0

        subject_wise = []

        for sub in submissions:
            total_marks += sub["marks"]
            total_max += sub["max_marks"]

            subject_wise.append({
                "subject": sub["subject"],
                "marks": sub["marks"],
                "max_marks": sub["max_marks"],
                "percentage": round((sub["marks"] / sub["max_marks"]) * 100, 2)
            })

        percentage = (total_marks / total_max) * 100 if total_max else 0

        return {
            "total_marks": round(total_marks, 2),
            "max_marks": total_max,
            "percentage": round(percentage, 2),
            "subjects": subject_wise
        }


    def calculate_class_average(self, all_students_results):
        """
        all_students_results = list of student percentages
        """

        if not all_students_results:
            return 0

        avg = sum(all_students_results) / len(all_students_results)
        return round(avg, 2)


    def rank_students(self, students):
        """
        students = [
            {"student_id": 1, "percentage": 85},
            ...
        ]
        """

        sorted_students = sorted(
            students,
            key=lambda x: x["percentage"],
            reverse=True
        )

        for i, student in enumerate(sorted_students, start=1):
            student["rank"] = i

        return sorted_students