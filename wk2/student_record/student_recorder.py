import json

def create_and_update_student(name,student_id):
    data = load_record()

    student_id = str(student_id)

    data[student_id] = name

    with open("student_records.json","w") as f:
        f.write(json.dumps(data))

    print(f"{name} was added to the records.")
    
    
def search_student(student_id):
    data = load_record()

    student_id = str(student_id)

    try:
        return data[student_id]
    
    except KeyError:
        return False

def delete(student_id):
    data = load_record()
    student_id = str(student_id)
    is_deleted = False

    try:
        del data[student_id]
        is_deleted = True
    
    except KeyError:
        is_deleted = False

    with open("student_records.json","w") as f:
        f.write(json.dumps(data))

    if is_deleted:
        print("Record deleted.")
    else:
        print("Record not found.")

def load_record():
    try:
        with open("student_records.json","r") as f:
            return json.load(f)
        
    except FileNotFoundError:
        return {}

while True:
    try:
        print("1. Add a student record")
        print("2. Delete a student record")
        print("3. Update a student name")
        print("4. Show all records")
        print("5. Search for student")
        print("6. Exit")
        inp = int(input("Enter an operation: "))

        if inp < 1 or inp > 6:
            print("Enter a valid value.")
            continue
        elif inp == 1:
            student_id = int(input("Enter the student number: "))
            name = input("Enter the student name: ").strip()

            create_and_update_student(name,student_id)

        elif inp == 2:
            student_id = int(input("Enter the student number: "))

            delete(student_id)

        elif inp == 3:
            student_id = int(input("Enter the student number: "))
            name = input("Enter the student name: ").strip()

            create_and_update_student(name, student_id)
        elif inp == 4:
            data = load_record()
            
            print("    ID      |         NAME       ")
            for key,value in data.items():
                print(f"{key}   | {value}")

        elif inp == 5:
            try:
                student_id = int(input("Enter student number: "))

                found = search_student(student_id)

                if found == False:
                    print("Record not found")
                else:
                    print("Record found.")

            except ValueError:
                print("Enter a valid student number.")

        elif inp == 6:
            break

    except ValueError:
        print("Enter a valid input.")