try:
    x=int(input("enter x="))
    ans=10/x
except ZeroDivisionError:
    print("number not divide by 0")

except ValueError:
    print("Input is not valid")

else:
    print(f"Ans={ans}")

finally:
    print("end of Program")