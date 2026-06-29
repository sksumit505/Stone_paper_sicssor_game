import random as rn
print("\n------------welcome_to_game_of_stone_papper_sicssor------------\n")
count_bot=0
count_user=0
match=0
while True:
    user_choice=input("Entre your choice:- ")
    option=["stone","paper","sicssor"]
    bot=rn.choice(option)

# computer win
    if bot==user_choice.lower():
         print("tie")
         count_user+=0
         count_bot+=0
    elif user_choice.lower()=="sicssor" and bot=="stone":
        print("bot win")
        count_bot+=1
    elif user_choice.lower()=="stone" and bot=="paper":
        print("bot win")
        count_bot+=1
    elif user_choice.lower()=="paper" and bot=="sicssor":
        print("bot win")
        count_bot+=1
#user win
    if user_choice.lower()=="sicssor" and bot=="paper":
        print("user_win")
        count_user+=1
    elif user_choice.lower()=="stone" and bot== "sicssor":
        print("user_win")
        count_user+=1
    elif user_choice.lower()=="paper" and bot=="stone":
        print("user_win")
        count_user+=1
    match+=1
    if match==3:
        if count_user>=count_bot:
            print(f"---------congraculation---------\n user_win_the_match_by:-{count_user}")
            print("\nthank_you_for_playing_our_game_you_win_the_match")
            
        else: 
            print(f"---------congraculation---------\n bot_win_the_match_by:-{count_bot}")
            print("\n       thank_you_for_playing_our_game_you_loss_the_match\nbetter_luck_next_time ")
        break

