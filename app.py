tasks =
print('--- Welcome to your First Real Program, dmac1988co! ---')
while True:
    print('\n1. Add a Task\n2. View All Tasks\n3. Exit and Upload to GitHub')
    choice = input('Choose an option (1-3): ')
    if choice == '1':
        new_task = input('What do you need to get done? ')
        tasks.append(new_task)
        print('Task saved!')
    elif choice == '2':
        print('\n--- YOUR CURRENT TASKS ---')
        if not tasks: print('No tasks yet.')
        for i, t in enumerate(tasks, 1): print(f'{i}. {t}')
    elif choice == '3':
        print('Exiting program...')
        break
    else:
        print('Invalid choice, try again.')
