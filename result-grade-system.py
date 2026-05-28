name=input("Enter a name =")
marks1=int(input("enter engish marks="))
marks2=int(input("enter math marks="))
marks3=int(input("enter chemistry marks="))
marks4=int(input("enter physics marks="))
marks5=int(input("enter bio marks="))
total=(marks1+marks2+marks3+marks4+marks5)
if (marks1<35 or marks2<35 or marks3<35 or marks4<35 or marks5<35):
    print("total=",total)
    print("fail in one or more sub")
else:
    print(total)
    per=total/500*100
    print(per)   
    if per >=90:
        print("grade:A")
    elif per >=75:
        print("grade:B")
    elif per >=50:
        print("grade:C")
    elif per >=35:
        print("grade:P")
    else:
        print("grade:F")