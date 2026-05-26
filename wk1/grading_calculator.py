def get_equivalent(grade):
    if (grade >= 97):
        return 4.0
    elif (grade >= 93 and grade < 97):
        return 3.5
    elif (grade >= 89 and grade < 93):
        return 3.0
    elif (grade >= 85 and grade < 89):
        return 2.5
    elif (grade >= 80 and grade < 85):
        return 2.0
    elif (grade >= 75 and grade < 80):
        return 1.5
    else:
        return 0.5

while True:
    try:
        grade = float(input("Enter your grade in percentage: "))

        grade_equivalence = get_equivalent(grade)

        if grade < 0 or grade > 100:
            print("Please enter a valid range")
            continue
        else:
            print(grade_equivalence)
        break
        
    except ValueError:
        print("Enter a valid number")



