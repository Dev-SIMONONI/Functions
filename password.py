def checkPassword ():
     password = input("enter your password >>> ").strip()
     passLen = len(password)
     digit = False
     if passLen < 6:
          print("Weak password strength")
     elif passLen >= 6 and passLen <= 10:
          print("Medium password strength")
     elif passLen > 10:
          for char in password:
               if char.isdigit():
                    digit =True
                    break
     else:
          print("Your password dont meet our citeria try again")
     if digit == True:
          print("Strong password")
     else:
          print("Add number to password to make it strong")

checkPassword()
     
