maths = float(input("Enter Mathematics marks: "))
python = float(input("Enter Python marks: "))
chemistry = float(input("Enter Chemistry marks: "))

total = maths + python + chemistry
average = total / 3

print("Total:", total)
print("Average:", average)

if average >= 80:
    print("Grade: A")
elif average >= 60:
    print("Grade: B")
else:
    print("Grade: C")
