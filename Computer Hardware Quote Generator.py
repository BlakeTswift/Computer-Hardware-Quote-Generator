# Computer Hardware Quote Generator - www.101computing.net/computer-hardware-quote-generator

print("""
 _______________________________________________
/ 
\   __   __         __       ___  ___  __      
/  /  ` /  \  |\/| |__) |  |  |  |__  |__)     
\  \__, \__/  |  | |    \__/  |  |___ |  \     
/                                              
\             __   __             __   ___     
/  |__|  /\  |__) |  \ |  |  /\  |__) |__      
\  |  | /~~\ |  \ |__/ |/\| /~~\ |  \ |___     
/                                              
\   __        __  ___  ___                     
/  /  \ |  | /  \  |  |__                      
\  \__X \__/ \__/  |  |___                     
/                                              
\   __   ___       ___  __       ___  __   __  
/  / _` |__  |\ | |__  |__)  /\   |  /  \ |__) 
\  \__> |___ | \| |___ |  \ /~~\  |  \__/ |  \ 
/                                              
\________________________________________________
""")
#thisdict = {
#  "brand": "Ford",
#  "model": "Mustang",
#  "year": 1964
#}
#print(thisdict["brand"])

#------------

items_Dic = {
  "SS" : "",
  "SS$" : 0,
  "Storage" : "",
  "Storage$" : 0,
  "GPU" : "",
  "GPU$" : 0,
  "RAM" : "",
  "RAM$" : 0
}

def AnswerConverstionQ1():
  if picked == "c":
    items_Dic["SS$"] += 150/2
    return ("17' (£150)")
  elif picked == "b":
    items_Dic["SS$"] += 100/2
    return ("15.5' (£100)")
  elif picked == "a":
    items_Dic["SS$"] += 50/2
    return ("14' (£50)")
  else:
    return ("Not Proper Formating Restart!")
def AnswerConverstionQ2():

  if picked == "c":
    items_Dic["Storage$"] += 40/2
    return ("8GB (£40)")
  elif picked == "b":
    items_Dic["Storage$"] += 80/2
    return ("16GB (£80)")
  elif picked == "a":
    items_Dic["Storage$"] += 150/2
    return ("32GB (£150)")
  else:
    return ("Not Proper Formating Restart!")
def AnswerConverstionQ3():
  if picked == "c":
    items_Dic["GPU$"] += 350/2
    return ("4.0GHz (£350")
  elif picked == "b":
    items_Dic["GPU$"] += 200/2
    return ("3.2GHz (£200)")
  elif picked == "a":
    items_Dic["GPU$"] += 100/2
    return ("2.5GHz (£100)")
  else:
    return ("Not Proper Formating Restart!")
def AnswerConverstionQ4():
  if picked == "c":
    items_Dic["RAM$"] += 120/2
    return ("1TB SSD (£120)")
  elif picked == "b":
    items_Dic["RAM$"] += 60/2
    return ("512GB SSD (£60)")
  elif picked == "a":
    items_Dic["RAM$"] += 30/2
    return ("256GB HDD (£30)")
  else:
    return ("Not Proper Formating Restart!")



#-------------------

print("Use My Program To Estemate You PC price!")
print("All Answers Should be LowerCase One Letter Answers".upper())

#----------------

print("""
Please start by selecting a screen size:
      a) 14" (£50)
      b) 15.5" (£100)
      c) 17" (£150)
""")
picked = input("Select your option: a, b or c?").lower()
items_Dic.update ({"SS": AnswerConverstionQ1()})
print(AnswerConverstionQ1() + " Selected!")

#------------------


print("""
Next select your Storage:
    a. 256GB HDD (£30)
    b. 512GB SSD (£60)
    c. 1TB SSD (£120)
""")

picked = input("Select your option: a, b or c?").lower()
items_Dic.update ({"Storage": AnswerConverstionQ4()})
print(AnswerConverstionQ4() + ": Selected!")

#------------------


print("""
Next select your GPU's Clock Speed:
    a. 2.5GHz (£100)
    b. 3.2GHz (£200)
    c. 4.0GHz (£350)
""")

picked = input("Select your option: a, b or c?").lower()
items_Dic.update ({"GPU": AnswerConverstionQ3()})
print(AnswerConverstionQ3() + ": Selected!")

#------------------


print("""
Next select your RAM:
    a. 8GB (£40)
    b. 16GB (£80)
    c. 32GB (£150)
""")

picked = input("Select your option: a, b or c?").lower()
items_Dic.update ({"SS": AnswerConverstionQ2()})
print(AnswerConverstionQ2() + ": Selected!")

#------------------
#Your Custom Computer Quote:
 #- Screen Size: 15" (£100)
 #- RAM: 16GB (£80)
 #- CPU: 4.0GHz (£350)
 #- Storage: 1TB SSD (£120)
#TOTAL PRICE: £650

Total_Price = items_Dic["SS$"] + items_Dic["Storage$"] + items_Dic["GPU$"] + items_Dic["RAM$"]
print ("")
print("Your Custom Computer Quote:")
print("-ScreenSize:" + items_Dic["SS"])
print("-Ram:" + items_Dic["RAM"])
print("-GPU:" + items_Dic["GPU"])
print("-Storage:" + items_Dic["Storage"])

print("Total Price:" + str(Total_Price))

#---


