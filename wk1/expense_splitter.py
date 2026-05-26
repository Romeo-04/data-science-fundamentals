while True:

    try:
        total_expense = float(input("Enter Total Bill: "))

        if total_expense < 0:
            print("You cannot have negative expense.")
            continue

        split_by = int(input("How many are you in the group?"))

        contributors = []

        for i in range(split_by):
            person = input("Who are the people involved? ")
            contributors.append(person)
        
        contributions = []

        for contributor in contributors:
            coverage = float(input(f"How much did {contributor} contributed? "))
            contributions.append(coverage)
        
        supposed_split = total_expense/split_by

        debt = []

        for contribution in contributions:
            utang = supposed_split - contribution
            debt.append(utang)
        
        for i,j in zip(contributors,debt):
            if j > 0:
                print(f"May utang si {i} na {j} sa grupo")
            if j < 0:
                print(f"Nagcover si {i} ng {j * -1} pesos")
        break
        
    except ValueError:
        print("Enter a valid number.")

