# ------------------------------------------------------------------------------------------ #
# Title: Assignment05
# Desc: This assignment demonstrates using dictionaries, files, and exception handling
# Change Log: (Who, When, What)
#   RRoot,1/1/2030,Created Script
#   Robby Hanovich, 17 May 2026, Create script.
# ------------------------------------------------------------------------------------------ #

# Import the json library
import json

# Define and Initialize Constants
MENU: str = '''
---- Course Registration Program ----
  Select from the following menu:  
    1. Register a Student for a Course.
    2. Show current data.  
    3. Save data to a file.
    4. Exit the program.
----------------------------------------- 
'''
FILE_NAME: str = "Enrollments.json"

# Define and Initialize Variables
student_first_name: str = ""  #Holds the first name of a student entered by the user.
student_last_name: str = ""  #Holds the last name of a student entered by the user.
temp_string: str = ""  #Temp string used for string manipulations
course_name: str = "" #Holds the name of a course entered by the user.
menu_choice: str = "" #Hold the choice made by the user.
student_data: dict [str,str] = {} #dictionary for each row of student data
students: list [dict[str,str]] = [] #list containing rows of student data
file_data: str = "" #Holds the data to write to the file
file = None  #Holds a reference to an opened file.

# When the program starts, read the "Enrollments.json" data into the students list of dictionaries (table)
# Extract the data from the file

#Check to see if "Enrollments.json" exists.  If it does exist, open and read data into students list else create "Enrollments.json"
try:
    with open (FILE_NAME,"r") as file: # attempt to open file with read access and read in data
        students = json.load (file)
        file.close ()

except FileNotFoundError:   # file was not found so create it and close it
    print (f"\n\nCaution {FILE_NAME} not found.  Creating {FILE_NAME}.\n")
    file = open (FILE_NAME,"w")
    file.close ()

except json.JSONDecodeError:     #file was empty just close it
    print (f"\n\nCaution {FILE_NAME} was empty.\n")

## Present and Process the data
while True:

    # Present the menu and process choices
    print (MENU)
    menu_choice = input ("What would you like to do: ")

    match menu_choice:
        case "1":  #prompt for studen name and course information
            try:    #input error handling
                student_first_name = input( "Enter the student's first name: ")
                # ensure user entry contains non-alphabetic characters, but allow compound names separated by spaces or hypens
                temp_string = student_first_name.replace(" ","") # strip spaces from string
                temp_string = temp_string.replace("-","") # strip hyphens from string

                if not temp_string.isalpha ():    #user entry contains non-alphabetic characters
                    raise ValueError ("Entry can only have alphabetic characters, spaces, or hypens.")

                student_last_name = input("Enter the student's last name: ")
                # ensure user entry contains non-alphabetic characters, but allow compound names separated by spaces or hypens
                temp_string = student_last_name.replace(" ","") # strip spaces from string
                temp_string = temp_string.replace("-","") # strip hyphens from string

                if not temp_string.isalpha ():    #user entry contains non-alphabetic characters
                    raise ValueError ("Entry can only have alphabetic characters.")

                course_name = input ("Please enter the name of the course: ")
                student_data = {"StudentFirstName": student_first_name,"StudentLastName":student_last_name,
                                "CourseName":course_name} #save the student data as a row
                students.append (student_data)

            except ValueError as e:
                print (f"\nUser provided invalid characters.  Disregarding entry and continuing.\n")

        case "2": #show the current data
            if students == []:   #check for no data
                print (f"\nNo entries this session.\n")
            else:
                print (f"\nDisplaying this session's entries:\n")
                for student_data in students:  #Step through each row of student data and print it out
                    print (f"{student_data["StudentFirstName"]},{student_data["StudentLastName"]},{student_data["CourseName"]}")

        case "3": #save data to file
            try:
                file = open (FILE_NAME, "w")   # open file with write access and save data
                json.dump (students,file)
                file.close ()
                print (f"\nThe following data was been saved to {FILE_NAME}\n")

                for student_data in students: #print each row of data separated by a newline for readability
                    print (f"{student_data}")

            except Exception as e:
                print ("\nA unexpected Python error was encountered.\n")
                print (e, e.__doc__, type (e),sep="\n") #provide the details of the error, its documentation, and type

        case "4":  # exit the program
            print (f"\nExiting program.\nHave a great day!\n")
            break

        case _:  # respond to invalid entries
            print (f"\nInvalid entry, please try again.\n")

# ------------------------------------------------------------------------------------------ #
# End of script
# ------------------------------------------------------------------------------------------ #