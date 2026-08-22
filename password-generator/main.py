import random
import string

def generate_password(length=8):

    punc = "&*$@#"
    mystring = string.digits + string.ascii_letters + punc

    #mypass = "".join(random.choice(mystring) for _ in range(length))

    mypass = "".join(random.sample(mystring,length))
    return mypass

print("Your Password is:", generate_password())


