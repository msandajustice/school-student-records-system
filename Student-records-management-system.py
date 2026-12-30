
print("\n============================================")
print("      SCHOOL STUDENT RECORDS SYSTEM")
print("============================================")


students = []


def register_student(name, reg_number, age, course):
    for student in students:
        if student["reg_number"] == reg_number:
            return False
    records = {
        "name": name.strip().title(),
        "reg_number": reg_number.upper(),
        "age": age,
        "course": course.strip().title()
    }
    students.append(records)
    return True
        

def display_students():
    print("====================================")
    print("        REGISTERED STUDENTS")
    print("====================================")

    if len(students) == 0:
        return False
    else:
        for count, record in enumerate(students, start=1):
            print(f"Student: {count}")
            for key, value in record.items():
                print(f"{key} : {value}")
    

def search_students(regnumber):
    regnumber = regnumber.upper()
    for student in students:
        if student["reg_number"] == regnumber:
            return student
    return None

def update_student_details(student_regnumber, new_details):
    student_regnumber = student_regnumber.upper()
    for record in  students:
        if record["reg_number"] == student_regnumber:
            record.update(new_details)
            return True
        
    return False

def delete_student(regnum):
    regnum = regnum.upper()
    for records in students:
        if records["reg_number"] == regnum:
            students.remove(records)
            return True
        
    return False

