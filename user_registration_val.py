name = input("Enter username : ")
email    = input("Enter email    : ")
pwd      = input("Enter password : ")

res = True
if len(name)==0 or len(name)<5:                     
    print("Username must be at least 5 characters ")
    res=False

if '@' not in email or '.' not in email:            
    print("Email must contain '@' and '.' ")
    res=False

a=False
for i in pwd:           
    if i.isdigit():
        a = True

if len(pwd)<8:                                          
    print("Password must be at least 8 characters ")
    res=False

if a!=True:
    print("password must contain at least one number ")  
    res=False
    

if res:
    print("Registration successful")


    
        
    

