n=int(input("Enter age:"))
if n>=21:
    m=int(input("Enter salary:"))
    if m>=3000:
        s=int(input("Enter credit score:"))
    else:print("Rejected")
    if s>=700:
        print("Loan approved")
    else:
        print("Rejected")
else:
 print("Rejected")