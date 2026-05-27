def checkPalindromeOrNot(string):
    left = 0
    right =len(string) -1

    while left< right:
        print("This is left", left, string[left])
        print("This is right" , right, string[right])
        if string[left] != string[right]:
             return False
        
       
        left = left + 1
        right = right -1 
       

    return True

print(checkPalindromeOrNot("heleh"))

print("hello world")
