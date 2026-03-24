
from tabulate import tabulate
import re
import json
import os
import sys
class File:
    def __init__(self, filename):
        if not filename.endswith(".json"):
            filename += ".json"
        self.filename = filename
        self.data = []
    def create(self):
        """ ქმნის ახალ JSON ფაილს, თუ ის არ არსებობს """
        if os.path.exists(self.filename):
            return False
        try:
            with open(self.filename,"w") as file:
                json.dump(self.data, file , indent=4)
            return True
        except Exception as e:
            return False
    def load(self):
        """ ტვირთავს მონაცემებს არსებული ფაილიდან """
        if os.path.exists(self.filename):
            try:
                with open(self.filename,"r") as file:
                    self.data = json.load(file)
                return True
            except (json.JSONDecodeError, Exception):
                return False
    def save(self):
        """ ინახავს მიმდინარე მონაცემებს ფაილში """

        with open(self.filename,"w") as file:
            json.dump(self.data,file,indent=4)


class Semester:
    @staticmethod
    def create(fo):
        """ ახალი სემესტრის შექმნის ლოგიკა """
        try:
            # 1. სემესტრის სახელის ვალიდაცია (დუბლიკატის შემოწმება)


            while True:
                semester_name = input("Name: ").strip().capitalize()
                name_exists = False
                for sem in fo.data:
                    if sem['semester_name'] == semester_name:
                        name_exists = True
                        break
                if name_exists:
                    print(f"Error Semester '{semester_name}' already exists!")
                else:
                    break
            sem = {"semester_name": semester_name}
            while True:
                number_subject = input("Number of subjects: ").strip()
                if number_subject.isdigit():
                    number_subject = int(number_subject)
                    break
                else:
                    print("wrong Number")
                    continue
            subjects = []
            grading_system = {"A": 4 , "B" : 3 , "C" : 2 , "D" : 1 , "F" : 0}
            # 2. საგნების დამატების ციკლი


            for i in range(1,number_subject + 1):
                print(f"Entering subject #{i}")
                # საგნის სახელის ვალიდაცია სემესტრის შიგნით


                while True:
                    subject_name = input("Name: ").strip().capitalize()
                    name_exists = False
                    for sub in subjects:
                        if sub['name'] == subject_name:
                            name_exists = True
                            break
                    if name_exists:
                        print(f"Error Subject '{subject_name}' already exists!")
                    else:
                        break
                while True:
                    try:
                        credit = int(input("credits: ").strip())
                        if credit > 0:
                            break
                    except ValueError:
                        continue
                    # ნიშნის ვალიდაცია


                while True:
                    grade = input("Grade(A,B,C,D,F): ").strip().upper()
                    if grade in grading_system:
                        point = grading_system[grade]
                        break
                    else:
                        print(f"Error: '{grade}' is not valid grade. Use A, B, C, D, or F.")
                        # საგნის მონაცემების შეფუთვა


                subject_data = {"name": subject_name,
                                "credit": credit,
                                "grade" : grade,
                                "point" : point,
                                }
                subjects.append(subject_data)
            sem["subjects"] = subjects
            return sem

        except ValueError:
            return False
    @staticmethod
    def edit(fo):
        """ არსებული სემესტრების და საგნების რედაქტირება """
        if not fo.data:
            print("Semester dont exist")
            return
        # სემესტრების ჩამონათვალი


        print("\nExisting Semesters:")
        for i , sem in enumerate(fo.data, start=1):
            print(f"{i}) {sem['semester_name']}")

        choice = input("Choose semester for edit: ").strip()
        v_input = valid_input(choice)
        if v_input and 1 <= v_input <= len(fo.data):
            print(f"Editing {fo.data[v_input - 1]['semester_name']}")
            selected_sem = fo.data[v_input - 1]
            print("1) Edit")
            print("2) DELETE")
            edit_choice = input("Choice: ").strip()
            valid_edit_choice = valid_input(edit_choice)
            if valid_edit_choice and 1 <= valid_edit_choice <= 2:
                if valid_edit_choice == 1:
                    # საგნების ჩამონათვალი
                    print("\n1) Edit Existing Subject")
                    print("2) Add New Subject")
                    sub_action = valid_input(input("Choice: ").strip())
                    if sub_action == 1:
                        if not selected_sem['subjects']:
                            print("No subjects to edit!")
                        else:
                            for i , sub in enumerate(selected_sem['subjects'],start=1):
                                print(f"{i}) {sub['name']} (Grade: {sub['grade']})")
                            sub_choice = input("Choose subject for edit: ").strip()
                            v_sub_choice = valid_input(sub_choice)
                            if v_sub_choice and 1 <= v_sub_choice <= len(selected_sem['subjects']):
                                selected_sub = selected_sem['subjects'][v_sub_choice - 1]
                                print("\n1) Edit")
                                print("2) DELETE")
                                edit_sub_choice = input("Choice: ").strip()
                                valid_edit_sub_choice = valid_input(edit_sub_choice)
                                if valid_edit_sub_choice and 1 <=valid_edit_sub_choice <= 2:
                                    if valid_edit_sub_choice == 1:
                                        print(f"\nEditing: {selected_sub['name']}")
                                        print("1) Edit credit")
                                        print("2) Edit grade")
                                        edit_choice = input("What to change? (1/2): ").strip()
                                        valid_edit_choice = valid_input(edit_choice)
                                        if valid_edit_choice and 1 <= valid_edit_choice <= 2:
                                            if valid_edit_choice == 1:
                                                while True:
                                                    try:
                                                        new_credit = int(input(f"Enter new credit for {selected_sub['name']}: ").strip())
                                                        if new_credit > 0:
                                                            break
                                                    except ValueError:
                                                        print("Invalid credit")
                                                selected_sub['credit'] = new_credit
                                                fo.save()
                                                print(f"{selected_sub['name']} updated!")

                                            elif valid_edit_choice == 2:
                                                grading_system = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
                                                while True:
                                                    new_grade = input(f"Enter new grade for {selected_sub['name']} (A-F): ").strip().upper()
                                                    if new_grade in grading_system:
                                                        selected_sub['grade'] = new_grade
                                                        selected_sub['point'] = grading_system[new_grade]
                                                        fo.save()
                                                        print(f"Updated {selected_sub['name']} to {new_grade}!")
                                                        break
                                                    else:
                                                        continue
                                    else:
                                        confirm = input("Are you sure? (y/n): ").lower()
                                        if confirm == 'y':
                                            selected_sem['subjects'].pop(v_sub_choice - 1)
                                            fo.save()


                    else:
                        print("\nAdding new subject...")
                        grading_system = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}
                        while True:
                            subject_name = input("Name: ").strip().capitalize()
                            name_exists = False
                            for sub in selected_sem['subjects']:
                                if sub['name'] == subject_name:
                                    name_exists = True
                                    break
                            if name_exists:
                                print(f"Error Subject '{subject_name}' already exists!")
                            else:
                                break
                        while True:
                            try:
                                credit = int(input("credits: ").strip())
                                if credit > 0:
                                    break
                            except ValueError:
                                continue
                        while True:
                            grade = input("Grade(A,B,C,D,F): ").strip().upper()
                            if grade in grading_system:
                                point = grading_system[grade]
                                break
                            else:
                                print(f"Error: '{grade}' is not valid grade. Use A, B, C, D, or F.")
                        subject_data = {"name": subject_name,"credit": credit,"grade" : grade,"point" : point,}
                        selected_sem['subjects'].append(subject_data)
                        fo.save()





                else:
                    confirm = input(f"Are you sure you want to delete '{selected_sem['semester_name']}'? (y/n): ").lower()
                    if confirm == 'y':
                        fo.data.pop(v_input - 1)
                        fo.save()
                        print("Semester Deleted Successfully!")
                        return


            else:
                print(f"\nError: Please enter a number between 1 and {len(selected_sem['subjects'])}!")
        else:
            print(f"\nError: Please enter a number between 1 and {len(fo.data)}!")
    @staticmethod
    def gpa(fo):
        overall_credits = 0
        overall_credits_x_points = 0
        for semester in fo.data:
            for subject in semester['subjects']:
                sum_of_credits = subject['credit']
                sum_of_points = subject['point']
                overall_credits += sum_of_credits
                overall_credits_x_points += (sum_of_credits * sum_of_points)
        if overall_credits > 0:
            final_gpa = overall_credits_x_points / overall_credits
            print(f"Your overall GPA is: {final_gpa:.2f}")
        else:
            print("No credits found!")
    @staticmethod
    def display_all(fo):
        if not fo.data:
            print("\nNo academic data found!")
            return
        table = []
        grand_total_credits = 0
        grand_total_points = 0
        for sem in fo.data:
            sem_credits = 0
            sem_points = 0
            for subject in sem['subjects']:
                sub_credits = subject['credit']
                sub_points = subject['point']
                sem_credits += sub_credits
                sem_points += (sub_credits * sub_points)
                grand_total_credits += sub_credits
                grand_total_points += (sub_credits * sub_points)
            if sem_credits > 0:
                sem_gpa = sem_points / sem_credits
            else:
                sem_gpa = 0



            table.append([sem['semester_name'],
                        len(sem['subjects']),
                        sem_credits,
                        f"{sem_gpa:.2f}"])

        print("\n" + "="*50)
        print("           ACADEMIC SUMMARY REPORT")
        print("="*50)
        headers = ["Semester", "Subjects", "Credits", "GPA"]
        print(tabulate(table, headers=headers, tablefmt="fancy_grid"))

        if grand_total_credits > 0:
            overall_gpa = grand_total_points / grand_total_credits
        else:
            overall_gpa = 0

        print(f"\nTotal Credits: {grand_total_credits}")
        print(f"Overall Cumulative GPA: {overall_gpa:.2f}")
        print("="*50 + "\n")


def main():
    while(True):
        main_menu()
        choice = input("Input: ").strip()
        v_input = valid_input(choice)
        if v_input not in range(1,5) or v_input == None:
            continue
        if v_input == 1: #
            file = File(input_name())
            if file.create():
                while True:
                    create_file_options()
                    sem_choice =valid_input(input("Input: ").strip())
                    if sem_choice == 1:
                        new_sem = Semester.create(file)
                        if new_sem:
                            file.data.append(new_sem)
                            file.save()
                            print("Semester saved!")
                    if sem_choice == 2:
                        Semester.edit(file)
                    if sem_choice == 3:
                        Semester.gpa(file)
                    if sem_choice == 4:
                        break
            else:
                print("File not created (something was wrong)\n")
                continue
        elif v_input == 2:
            file = File(input_name())
            if file.load():
                while True:
                    load_file_option()
                    option = input("Input: ").strip()
                    v_option = valid_input(option)
                    if v_option and 1 <= v_option <= 3:
                        if v_option == 1:
                            new_sem = Semester.create(file)
                            if new_sem:
                                file.data.append(new_sem)
                                file.save()
                        elif v_option == 2:
                            Semester.edit(file)
                        else:
                            break

            else:

                print("File can't load\n")
                continue
        elif v_input == 3:
            file = File(input_name())
            if file.load():
                Semester.display_all(file)
                input("Press Enter to return to main menu...")
            else:
                print("Error: Could not find or load file ")

        elif v_input == 4:
            sys.exit("Goodbye")



def main_menu():                                      #main menu of the program
    menu = [["1) Create New File "," Set up new database"],
            ["2) Load Existing File "," Open your saved grades"],
            ["3) View All Semesters"," Outputs all semesters"],
            ["4) Exit "," Close the program"]]
    print(tabulate(menu,headers=("Key","Description"),tablefmt="fancy_grid"))


def valid_input(c):
    pattern = r"^([0-9])[.)]?$"
    matches = re.search(pattern,c)
    if matches:
        return int(matches.group(1))
    return None
def input_name():                                        #file name
    return input("name: ").strip()
def create_file_options():
    menu = [
        ["1) Create Semester"],
        ["2) Edit Semester"],
        ["3) Calculate GPA"],
        ["4) Go Back"]
    ]
    print(tabulate(menu,tablefmt="fancy_grid"))
def load_file_option():
    menu = [["1) Add Semester"],
            ["2) Edit Semester"],
            ["3) Go Back"]]
    print(tabulate(menu,tablefmt="fancy_grid"))

if __name__ == "__main__":
    main()
