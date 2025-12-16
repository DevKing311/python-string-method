
#CAPITALIZE
#Converts the first character of the string to uppercase and the rest to lowercase.
a= "hello world".capitalize()
print(a)
a= "hello world"
print(a.capitalize())
a= "heLLo WORld"
print(a.capitalize())

#title: Converts the first character of each word to uppercase and the remaining characters to lowercase.
a= "my name is kingsley omah".title()
print(a)
a= "MY name is KINGSLEY omah"
print(a.title())

#count: helps to count the number of the particular string and returns 0 if there is none.
a= "my name is kingsley omah".count('a')
print(a)
a= "MY name Is KINGSLEY omah"
print(a.count('IN'))

# Startswith: Returns True if the string starts with the specified prefix, otherwise False.
a = "hello world".startswith("he") 
print(a)
a="hello world".startswith("wo") 
print(a)
a="hello world".startswith("Hello")  
print(a)

#endswith:Returns True if the string ends with the specified suffix, otherwise False.
a ="hello world".endswith("ld") 
print(a)
a="hello world".endswith("world!") 
print(a)
a= "hello world".endswith("WORLD") 
print(a)

#replace: it helps to replace the string with the new string

a="hello world".replace("world", "there") 
print(a)
a="banana".replace("na", "ma") 
a= "aaaaa".replace("a", "b", 2) # 'bbaaa' (replaces first 2 occurrences)
print(a)

#strip Removes both leading and trailing characters (spaces by default) from the string.
a= " hello ".strip() 
print(a)
a= "\n\nhello\n\n".strip() 
print(a)
a= "***hello***".strip('*') 
print(a)
a= "--hello--".strip("-") 
print(a)

#upper() / lower(): upper convert all to upper case while lower do the reverse
#split:
txt = "welcome to the jungle"
x = txt.split()
print(x)
