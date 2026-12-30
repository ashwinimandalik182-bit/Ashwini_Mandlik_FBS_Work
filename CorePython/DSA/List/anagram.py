str1 = input("Enter String:")
str2 = input("Enter String:")

if len(str1) != len(str2):
    print("Not Anagram")
else:
    for ch in str1:
        if ch in str2:
            str2 = str2.replace(ch, "", 1)
        else:
            print("Not Anagram")
            break
    else:
        print("Anagram")