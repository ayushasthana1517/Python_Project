#write a program to give grade A between 76 to 100, grade B between 51 to 75, grade C 26 to 50 and grade D 
#0 to 25.

marks = 85
if marks>0 and marks<=25:
    print("Grade D")
elif marks>25 and marks<=50:
    print("Grade B")
elif marks>50 and marks<=75:
    print("Grade c")
else:
    print("Grade A") 

#write a program to check whether you are eligible for voting or not.

age = 24
if age>=18:
    print("eligible to vote")
else:
    print("not eligible")

#write a program to check whether you are eligible to vote and marriage or not.

age = 25

if age>=18 and age>=21:
    print("eligible for both")
elif age>=18 and age<=21:
    print("eligible to vote but not for mrg")
else:
    print("not eligible")

