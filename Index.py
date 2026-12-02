print('Hello i am an AI bot')
print('Whats your name? ')
name=input()
print(f'Nice to meet you, {name}!')
print('How are you feeling today? Good or Bad?')
mood=input().lower()
if mood == 'good':
    print("I am glad to hear!")
elif mood == 'bad':
    print('I am sorry to hear that. I hope things get better soon.')
else:
    print('I see. sometimes its hard to put feelings into words.')


print(f'It was nice chatting with you, {name}. Goodbye!')
