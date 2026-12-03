def is_palindrome(s):
    if(len(s) <= 1): #This is my base case
        return True
    if(s[0] != s[-1]):
        return False
    return is_palindrome(s[1:-1])

print(is_palindrome("racecar"))
print(is_palindrome("abba"))
print(is_palindrome("hello"))
print(is_palindrome("abca"))
print(is_palindrome("a"))
print(is_palindrome(""))