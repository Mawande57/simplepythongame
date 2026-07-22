#This is a dungeon escape game , where a user wakes up in a random room with options for his survival!!!!! no comments are provided the naming conversion makes it easy to understand


import time
import random

def intro():
    print("===================================")
    print("          DUNGEON ESCAPE            ")
    print("===================================")


    print("You Just woke up in the dungeon room")
    print("You slowly wake up...Your head hurts.  ...The room is dark......You hear strange noises outside......\n")




def askname():
      return input("What is your name?:")

def askOpeneningChoices():
    return input("What do you wanna do?\n1. Go to Wooden door\n2. Go to Iron door\n"
                 "3. Check your status\n4. Check whats in BackPack\n"
                 "5. Quit\n(Please enter a number): ")

def askWoodenDoor():
    return input("Ooohhhh nooo A goblin jumps out! what do you wish to do?\n"
                 "1. Fight\n2. Run\n3. Talk\n(Please enter a number): ")

def askTreasureOptions():
     return input("\nWhat do you wish to do now with the treasure box \n1.Open \n2.Leave\n(Please enter a number):")

def askSpecialdoor():
     return input("Please what you want to do with the special door \n1.Open \n2.Ignore and go back to the main room\n(Please enter a number):")

def askbomboption():
     return input("what do you wish to do ? \n1.Put in bag weapons? \n2.Leave it(you will go back to the main room)\n(Please enter a number):")

inventory_bag = ["Sword" , "Torch"]

fight_result = (" Sorry you lost 20xp health!! going back to main room ",
                "Congtrattssss yo have won the game by defeting the goblin YOU WON"
                ,"Booom you found GOLD BACK  you automatically go back main room" , 
                "Yess you have found the final key and escaped!!!     YOU WON")

run_result = ("You have escaped the goblin and back at the Main room",
              "You have lost the goblin has cuaght you")

talk_result =("The goblin laughed at you ,you are now bck at the Main room ") 

iron_door_outcome = ("You have found treasure box ",
                     "ooooohhh bad , you got into a trap and lost " ,
                     "You just got a bomb ",
                     "Yesss you found a special door ")
treasure_box = ("You found keypad unlocker yesss!!" ,
                "Sorry nothing hear back to main room sorry"
                ,"You found a knife yess !!")


weapons = ["Fists"]


player_status = { "Name" : "", 
                 "health" : 100 ,
                "treasure" : inventory_bag , 
                "Gold" : 0,
                 "weapon" : weapons ,
                 "score" : 0}
def showlplayer():
    print("=" * 30)
    print("PLAYER STATUS")
    print("=" * 30)
    for attribute, value in player_status.items():
        # Capitalize attribute name and handle lists
        if isinstance(value, list):
            print(f"{attribute.capitalize()}: {', '.join(value)}")
        else:
            print(f"{attribute.capitalize()}: {value}")
    

def incrementgold():
     player_status["Gold"] +=1

def decreasegold():
     player_status["Gold"] -=1
def decreasehealth():
     player_status["health"] -=20

def incresehealth():
     player_status["health"] +=20

def addweapon(weapon):
     weapons.append(weapon)

def removeweapo(weapon):
     weapons.remove(weapon)

def addInventory(inventory):
     inventory_bag.append(inventory)

def incresescore():
     player_status["score"] +=1

def decreasescore():
     player_status["score"] -=1

def gobacktomain():
     print("redirecting you back to main options...")
  


def showbagpack():
    print(inventory_bag)
          
def printFightresult():
      random_number  = random.randint(0,len(fight_result)-1)
      return fight_result[random_number]

def runresults():
     random_number = random.randint(0,1)
     return run_result[random_number]


is_running  = True
intro()  
name  = askname()
player_status["Name"] = name 
 
is_running = True 

while is_running:
     choice = askOpeneningChoices()
     
     if not choice.isdigit():
          print("Please enter a valid number")
          gobacktomain()
          time.sleep(4)
          continue
     
     choice_num = int(choice)
     
     if choice_num < 1 or choice_num > 5:
          print("You can only choose from (1-5)")
          gobacktomain()
          time.sleep(4)
          continue
     
     if choice_num == 1:
        
          # Handle wooden door
         option  = askWoodenDoor()
         if not option.isdigit():
          print("Please enter a valid number")
          gobacktomain()
          time.sleep(4)
          continue
     
         option_num = int(option)
     
         if option_num < 1 or option_num > 3:
          print("You can only choose from (1-3)")
          gobacktomain()
          time.sleep(4)
          continue
         
         if option_num == 1:
              result = printFightresult()
              if result == fight_result[2]:
                   print(result)
                   incrementgold()
                   incresescore()
                   gobacktomain()
                   time.sleep(4)
                   continue
              
              elif result == fight_result[3] or result == fight_result[1]:
                   print("*****************************************")
                   print(result)
                   print("*****************************************")
                   is_running = False
              
              else:
                   print(result)
                   decreasehealth()
                   if player_status["health"] == 0 :
                        print("You health is used up , YOU LOOSE")
                        is_running = False
                   gobacktomain()
                   time.sleep(4)
                   continue
              
         elif option_num == 2:
              runoutcome = runresults()
              if runoutcome == run_result[0]:
                   print(f"{runoutcome}, but lost 20xp health")
                   decreasehealth()
                   if player_status["health"] == 0 :
                        print("You health is used up , YOU LOOSE")
                        is_running = False
                  
                   gobacktomain()
                   time.sleep(4)
                   continue
              else:
                   print(runoutcome)
                   is_running = False
         else:
              print(talk_result)
              incresescore()
              gobacktomain()
              time.sleep(4)
              continue
        
        
          
     elif choice_num == 2:
          # Handle iron door
          outcome = random.choice(iron_door_outcome)
          if outcome == iron_door_outcome[0]:
                print(outcome) 
                treasure_choice = askTreasureOptions()

                if not treasure_choice.isdigit():
                  print("Please enter a valid number")
                  gobacktomain()
                  time.sleep(4)
                  continue
     
                treasure_choice_num = int(treasure_choice)
     
                if treasure_choice_num < 1 or treasure_choice_num > 2:
                    print("You can only choose from (1-2)")
                    gobacktomain()
                    time.sleep(4)
                    continue
                if treasure_choice_num ==  1 :
                     treasure_result = random.choice(treasure_box)
                     if treasure_result == treasure_box[0]:
                          addInventory("keypad unlocker")
                          print(f"{treasure_result} goihg back to main")
                          gobacktomain()
                          time.sleep(4)
                          continue
                     elif treasure_result == treasure_box[1]:
                          print(treasure_result)
                          gobacktomain()
                          time.sleep(4)
                          continue
                     else:
                          print(treasure_result)
                          addweapon("Knife")
                          gobacktomain()
                          time.sleep(4)
                          continue
                     
          elif outcome == iron_door_outcome[1]:
               print(outcome)
               is_running = False
          elif outcome == iron_door_outcome[2]:
               print(outcome) 
               bomb_choice = askbomboption()

               if not bomb_choice.isdigit():
                  print("Please enter a valid number")
                  gobacktomain()
                  time.sleep(4)
                  continue
     
               bomb_choice_num = int(bomb_choice)
     
               if bomb_choice_num < 1 or bomb_choice_num > 2:
                   print("You can only choose from (1-2)")
                   gobacktomain()
                   time.sleep(4)
                   continue
               if bomb_choice_num == 1 :
                    addInventory("bomb")
                    gobacktomain()
                    time.sleep(4)
               else:
                    gobacktomain()
                    time.sleep(4)
                    continue
          else:
               print(outcome) 
               special_door_choice  = askSpecialdoor()
               if not special_door_choice.isdigit():
                  print("Please enter a valid number")
                  gobacktomain()
                  time.sleep(4)
                  continue
     
               special_door_choice_num = int(special_door_choice)
     
               if special_door_choice_num < 1 or special_door_choice_num > 2:
                   print("You can only choose from (1-2)")
                   gobacktomain()
                   time.sleep(4)   
                   continue
               if special_door_choice_num == 1:
                    print("****************8***************************")
                    print("You found the special door by luck YOU WON")
                    print("********************************************")
                    is_running = False
               else:
                     gobacktomain()
                     time.sleep(4)
                     continue
        
     elif choice_num == 3:
          # Show status
          showlplayer()
          gobacktomain()
          time.sleep(4)
        
     elif choice_num == 4:
          # Show backpack
           showbagpack()
           gobacktomain()
           time.sleep(4)

          
     elif choice_num == 5:
          print("Goodbye!")
          is_running = False
          break
     





