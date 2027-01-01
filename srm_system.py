# accepting student's name and marks in three subjects
def add_student():
    student_dict = dict()
    # allowed_char = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ ")
    student_name = input("Enter student's name: ")
    # if all(char in allowed_char for i in student_name)
    student_dict.update({"name": student_name})
    math_mark, phy_mark, geo_mark = input("Enter marks for Mathematics, Physics, and Geography(marks seperated by commas): ").split(",")
    student_dict.update([("Mathematics", math_mark), ("Physics", phy_mark), ("Geography", geo_mark)])
    try:
        data_validation(student_dict)
    except ValueError as error1:
        with open("error_log.txt", "a", encoding="utf-8") as file:
            print(f"error in marks entered: {error1}",file=file)
            print(f"--**--", file=file)
        print("marks entered not valid")
    else:
        add_details(student_dict)
        print(student_dict)
    # except ValueError as error2:
    #     with open("error_log.txt", "a", encoding="utf-8") as file:
    #         print(f"error in marks entered: {error2}",file=file)
    #         print(f"--**--", file=file)
    #     print("marks entered not valid")

# average marks calculation
def calculate_average(student_details):
    avg_mark = (int(student_details['Mathematics']) + int(student_details['Physics']) + int(student_details['Geography'])) / 3
    return avg_mark

# writing student's details into a file
def add_details(student_details):
    with open("students.txt", "a", encoding="utf-8") as file:
        print(f"--- ** ---", file=file)
        print(f"Name: {student_details['name']}", file=file)
        # print(f"Subject Marks", file=file)
        print(f"Mathematics: {student_details['Mathematics']} | Physics: {student_details["Physics"]} | Geography: {student_details['Geography']}", file=file)
        try:
            avg_marks = calculate_average(student_details)
            print(f"Average marks: {avg_marks:.2f}",file=file)
        except ValueError:
            raise
        # print(f"--- ** ---", file=file)

def display_students():
    try:
        with open("students.txt", "r", encoding="utf-8") as file:
            students_details = file.read()
    except FileNotFoundError:
        print(f"Error: file {students.txt} not found")
    except OSError as error:
        print(f"error: {error}")
    else:
        print(students_details)

def display_error_log():
    try:
        with open("error_log.txt", "r", encoding="utf-8") as file:
            error_list = file.read()
    except FileNotFoundError:
        print(f"Error: file {students.txt} not found")
    except OSError as error:
        print(f"error: {error}")
    else:
        print(error_list)

def data_validation(student_details):
    student_name = student_details.get("name", "Unknown")
    for subject, raw_mark in student_details.items():
        if subject == "name":
            continue
        try:
            mark = float(raw_mark)
        except(ValueError, TypeError) as err:
            raise ValueError(
                f"{student_name} marks entered for {subject} is not valid"
            ) from err
        if not(0 <= mark <= 100):
            raise ValueError(
                f"{student_name} marks for {subject} is not within range 0 to 100"
            )
    return True

