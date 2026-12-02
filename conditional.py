# Python If, Elif & Else Statements 🐍

"""

Imagine karo, aap exam dene gaye ho.

Agar aapke marks 90 ya usse zyada hain, toh Grade A milega.

Agar marks 60 ya usse zyada hain, toh Grade B.

Aur agar marks 35 se kam hain, toh unfortunately aap fail ho jaoge!

Lekin Python ko kaise pata chalega ki kis student ko kya result dena hai?

Iske liye Python mein hum use karte hain if, elif aur else statements!

Chalo, simple examples ke saath samajhte hain.



### 2. Introduction

Python mein conditional statements ka use tab hota hai jab humein kisi condition
ke basis par decision lena hota hai.

Python mein hum mainly three keywords samjhenge:

- if
- elif
- else

"""


"""
3. IF Statement

Sabse pehle samajhte hain IF statement.

IF ka matlab hai: agar condition True hai, toh uske andar ka code execute hoga.

Example:

"""


"""
age = 20

if age > 18: #20 > 18 
    print("You can vote!")
elif age == 18: #18 == 18 
    print("Make voting card")
else:
    print("You cannot vote")

"""

"""

4. ELSE Statement

Lekin agar condition False ho toh?

Yahan ELSE ka use hota hai.

Example:
"""



"""

age = 17

if age >= 18: # 17 >=18
    print("You can vote!")
else:
    print("You cannot vote!")

"""



"""
 5. ELIF Statement

Ab imagine karo ki humein sirf pass ya fail nahi, balki different grades bhi check karne hain.

Yahan ELIF ka use hota hai.

ELIF ka matlab hai: agar pehli condition False hai, toh next condition check karo.

Example:


"""



""""
marks = 75

if marks >= 90: # 75 >=90 x
    print("Grade A")
elif marks >= 60: # 75 >=60 
    print("Grade B")
elif marks >= 35:
    print("Grade C")
else:
    print("Fail")
"""





"""
6. Quick Revision

Toh quickly revise karte hain:

IF – Pehli condition check karta hai.

ELIF – Additional conditions check karta hai.

ELSE – Jab koi bhi condition True nahi hoti, tab execute hota hai.
"""






#7. Question for You


temperature = 3

if temperature > 35: #30>35
    print("Very Hot")
elif temperature >= 25: # 30 >=25
    print("Warm")
else:
    print("Cold")


#Comment karke batao: Very Hot, Warm ya Cold?


