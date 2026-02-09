a=int(input("Enter a year:"))
if a % 400==0 or a % 4==0 and a % 100!=0:
    print("It is an leap year")
else:
    print("It is not an leap year")
    