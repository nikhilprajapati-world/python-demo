import random
import string

#Function for password generator with length
def generate_password(length=8):

    # Ensure only below punctuation is used 
    punc = "&*$@#"
    mystring = string.digits + string.ascii_letters + punc

    #mypass = "".join(random.choice(mystring) for _ in range(length))
    
    # join the string and generate non-unique password from .sample
    mypass = "".join(random.sample(mystring,length))
    return mypass

print("Your Password is:", generate_password())


