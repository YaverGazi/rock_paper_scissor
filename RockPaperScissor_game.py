

import random
emoji ={'r':'🪨','s':'✂️','p':'📜'}
while True:
    choices=('r','s','p')
    user_choices=input('rock,paper,scissor ? r,s,p').lower()
    if user_choices not in choices:
        print('invalid choice')
    computer_choice=random.choice(choices)
   
    if user_choices == computer_choice:
        print('try again')
    elif user_choices == 'r' and computer_choice == 'p':
        print('user won!!')
    elif user_choices == 'r'and computer_choice == 's':
        print('user won!!')   
    elif user_choices == 's' and computer_choice == 'p':
        print('user won!!')
    elif user_choices == 'p' and computer_choice == 'r':
        print('computer won!!')
    elif user_choices == 's'and computer_choice == 'r':
        print('computer won!!')   
    elif user_choices == 'p' and computer_choice == 's':
        print('computer won!!')
                
    print(f'your choice {emoji[user_choices]}')
    print(f'computer choice {emoji[computer_choice]}')
