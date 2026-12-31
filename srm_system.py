# accepting student's name and marks in three subjects
def add_student():
    student_dict = dict()
    # allowed_char = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ ")
    student_name = input("Enter student's name: ")
    # if all(char in allowed_char for i in student_name)
    student_dict.update({"name": student_name})
    math_mark, phy_mark, geo_mark = input("Enter marks for Mathematics, Physics, and Geography(marks seperated by commas): ").split(",")
    student_dict.update([("Mathematics", math_mark), ("Physics", phy_mark), ("Geography", geo_mark)])
    print(student_dict)

# average marks calculation
def calculate_average(student_details):
    avg_mark = (int(student_details['Mathematics']) + int(student_details['Physics']) + int(student_details['Geography'])) / 3
    return avg_mark

# writing student's details into a file
def add_details(student_details):
    with open("student_records.txt", "a", encoding="utf-8") as file:
        print(f"--- ** ---", file=file)
        print(f"Name: {student_details['name']}", file=file)
        # print(f"Subject Marks", file=file)
        print(f"Mathematics: {student_details['Mathematics']} | Physics: {student_details["Physics"]} | Geography: {student_details['Geography']}", file=file)
        print(f"Average marks: {calculate_average(student_details):.2f}",file=file)
        # print(f"--- ** ---", file=file)
