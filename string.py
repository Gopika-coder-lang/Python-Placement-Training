#Anagram or not
a=input().strip()
b=input().strip()
if sorted(a)==sorted(b):
    print(a,"and",b,"are Anagrams.")
else:
    print(a,"and",b,"are Not Anagrams.")


#Equal or not
a=input().strip()
b=input().strip()
if sorted(a)==sorted(b):
    print(a,"and",b,"are Anagrams.")
else:
    print(a,"and",b,"are Not Anagrams.")

#pangram or not
a=input().lower() 

for letter in "abcdefghijklmnopqrstuvwxyz":
    if letter not in a:
        print("Not Pangrams")
        break
else:
    print("Pangrams")


#Isogram or not
word=input().lower().strip()
if len(set(word))==len(word):
    print("ISOGRAM")
else:
    print("NOT ISOGRAM")

#Reverse the stringa
sentence=input().strip()
words=sentence.split()    
reversed_words=words[::-1]  
reversed_sentence=" ".join(reversed_words)  
print(reversed_sentence)

#check whether it is strong or weak
password=input()
length=len(password)
u=0
l=0
n=0
s=0
if length>=8:
    for g in password:
        if g.isupper():
            u=1
        elif g.islower():
            l=1
        elif g.isdigit():
            n=1
        else:
            s=1
if(u+l+n+s==4):
    print("Strong password")
else:
    print("Weak password")

#check whether brackets are balanced in expression
n=input()
count=0
for a in n:
    if a=='(':
        count+=1
    elif a==')':
        count-=1
    if count<0:   
        break
if count==0:
    print("Balanced")
else:
    print("Unbalanced")


