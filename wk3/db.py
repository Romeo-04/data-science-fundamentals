import sqlite3

# Learnings:
# - We can use equals in a parameter passing to set default value
# - We can skip the commit after using a read-only command
# - We can add an error checker using the .Error method

DB = "test.db"

def create_record(email, name, age):
    with sqlite3.connect(DB) as connection:
        cur = connection.cursor()

        query = '''
        INSERT INTO Students(email,name,age) VALUES(?,?,?);
        '''

        cur.execute(query,(email,name,age,))

        connection.commit()

def read_record():
    with sqlite3.connect(DB) as connection:
        cur = connection.cursor()

        query = '''
        SELECT * FROM Students;
        '''
        return cur.fetchall()


def update_record(email,name=None,age=None):
    with sqlite3.connect(DB) as connection:
        cur = connection.cursor()

        if name and age:
            query = '''
            UPDATE Students
            SET age = ?, name = ?
            WHERE email = ?
            '''

            cur.execute(query,(name,email,))
        elif age:
            query = '''
            UPDATE Students
            SET age = ?
            WHERE email = ?
            '''

            cur.execute(query,(age,email,))
        
        elif name:
            query = '''
            UPDATE Students
            SET name = ?
            WHERE email = ?
            '''

            cur.execute(query,(age,name,email,))
        
        connection.commit()
    
def delete_record(email):
        
    try:
        with sqlite3.connect(DB) as connection:
            cur = connection.cursor()

            query = '''
            DELETE FROM Students WHERE email = ?;
            '''

            cur.execute(query,(email,))

            connection.commit()
            
            # check if the cursor retrieved something, if not then no record was found.
            if (cur.rowcount == 0):
                print(f"There is no record of {email}.\n")
            else:
                print(f"Record for {email} deleted.\n")
    
    except sqlite3.Error as e:
        print("Database Error.")

try:
    print("Welcome to Student Database")
    print("1. Add a Student.")
    print("2. Update a Record.")
    print("3. Delete a Record.")
    print("4. Show all Records.")
    print("Please enter an action: ",end="")

    inp = int(input())

    if inp == 1:
        email = input("Please enter a valid email (example@fit.edu.ph):")
        name = input("Please enter a valid name (e.g. Juan Dela Cruz)")
        age = int(input("Please enter a valid age: \n"))

        create_record(email,name,age)

        print("Record added.")
    elif inp == 2:
        while True:
            print("What do you want to change? \n")
            print("1. Age\n")
            print("2. Name\n")
            print("3. Both\n")

            option = int(input())
            
            match(option):
                case 1:

                    email = input("Enter a valid email: ")

                    print("Enter a valid Age:")
                    
                    while True:
                        try:
                            age = int(input())
                            
                            if age > 100 or age < 0:
                                print("Please enter a valid age.")
                            else:
                                break
                            
                        except ValueError as e:
                            print("Enter a valid integer.")
                    
                    update_record(email,None,age)
                    break

                case 2:
                    
                    email = input("Enter a valid email: ")

                    name = input("Enter a valid name: ")
                    
                    update_record(email,name, None)
                    break

                case 3:

                    email = input("Enter a valid email: ")

                    name = input("Enter a valid name: ")
                    
                    print("Enter a valid Age:")
                    
                    while True:
                        try:
                            age = int(input())
                            
                            if age > 100 or age < 0:
                                print("Please enter a valid age.")
                            else:
                                break
                            
                        except ValueError as e:
                            print("Enter a valid integer.")

                    update_record(email,name,age)
                    break

                case _:
                    print("Please enter a valid input.")


    elif inp == 3:
        email = input("Please enter a valid email: ")

        delete_record(email)

    elif inp == 4:
        read_record()

    else:
        print("Please enter a valid choice")


except ValueError as e:
    print("Enter a valid input.")



