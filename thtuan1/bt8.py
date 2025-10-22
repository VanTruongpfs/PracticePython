def checkPassword(password):
    upper=0
    lower=0
    digit=0
    special=0
    if(len(password)<8):
        return False
    else:
        for char in password:
            if char.isupper():
                upper += 1
            elif char.islower():
                lower += 1
            elif char.isdigit():
                digit += 1
            else:
                special += 1
    if(upper==0 or lower==0 or digit==0 or special==0):
        return False
    else:
        return True
print("Valid password: ",checkPassword('Truong@22'))
print("Invalid password: ",checkPassword('ssssdsd1'))