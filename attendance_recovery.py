
# Attendance Recovery Computation

total = int(input("Enter total number of classes: "))
attended = int(input("Enter attended classes: "))

if total > 0 and attended >= 0 and attended <= total:

    percentage = (attended / total) * 100

    print("\nAttendance Percentage:", percentage, "%")

    if percentage >= 75:
        print("Status: Eligible for examination")

    else:
        required = 0

        while ((attended + required) / (total + required)) * 100 < 75:
            required += 1

        print("Status: Not eligible")
        print("Additional classes required:", required)

else:
    print("Invalid input! Please enter correct values.")
