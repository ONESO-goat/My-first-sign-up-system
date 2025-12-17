import time
import json

#user database, grab usernames
user_db = {}

specialcharacter = '!@#$%&*^()+_-~`{\|[;:/?.,<>]}'


def intro():
  print("[ONESO]: Hey!")
  #time.sleep(2)
  print("[ONESO]: welcome to the best mini python user collector!")
  #time.sleep(2)
  print("[ONESO]: from oneso!")
  #time.sleep(2)
  print("[ONESO]: what is your name friend?\n")


def firstuser():
  while True:
    name1 = input("enter vaild username: \n")
    if name1.isdigit():
      print("[ONESO]: you're not a robot! i hope...anyways try again!\n")
    elif name1 in user_db:
        print("[ONESO]: sorry i have a friend with that name! I don't want to cause any confusion, my apologies but try again!")
        #time.sleep(2)
    else:
      print(f"[ONESO]: well hey there {name1}!")
      while True:
          #time.sleep(3)
        passworduser = input("enter password: \n")
          #for i in range(len(passworduser)):
        if len(passworduser) < 8:
          print("please enter a minimun of 8 characters.")

        elif len(passworduser) >= 8:
          #password_db.append(passworduser)
          user_db[name1] = passworduser
          print("loading....")
            #time.sleep(4)
          print("Character saved")
          return passworduser
    return name1


print("\n")
print("\n")
def seconduser():
  while True:
    name2 = input("[>2<] enter vaild username: \n")
    if name2.isdigit():
      print("[ONESO]: you're not a robot! i hope...anyways try again!\n")
    if name2 in user_db:
        print("[ONESO]: sorry i have a friend with that name! I don't want to cause any confusion, my apologies but try again!")
        #time.sleep(2)
    else:

      print(f"[ONESO]: well hey there {name2}!")
      while True:
          #time.sleep(3)
        passworduser2 = input("enter password: \n")
          #for i in range(len(passworduser)):
        if len(passworduser2) < 8:
          print("please enter a minimun of 8 characters.")

        elif len(passworduser2) >= 8:
          #password_db.append(passworduser2)
          print("loading....")
            #time.sleep(4)
          print("Character saved")
          user_db[name2] = passworduser2
          return passworduser2
        return name2
      
if __name__ == "__main__":
  intro()
  firstuser()
  seconduser()

  with open("user_db.json", "w") as f:
    json.dump(user_db, f)
    print("user database saved!")
    
    
    
    
    
