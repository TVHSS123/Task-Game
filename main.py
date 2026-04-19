import asyncio
import pyfiglet
import DateTime
import os
from rich import print

def clear(): os.system('cls' if os.name == 'nt' else 'clear')

async def tasks(name, age, job):
    print(f"Data was sending for {name} . . .")
    await asyncio.sleep(2)
    return {'name': name, 'age': age, 'job': job}

async def main():
    task = []
    task_data = []
    data = DateTime.DateTime()
    game_on = True
    number_retry = 1
    while game_on:
        print(f"""{pyfiglet.figlet_format('Task Game')}
        [bold grey37]Data Time: {data.year()} / {data.month()} / {data.day()}
        By: AboQaht
        Discord: q.rf
        Retry: {number_retry}
        """)
        print('\n      [green]---------- Enter Data ----------\n')
        
        name = input("Enter Your name => ")
        while not name:
            print("[bold red]     [-] Plsese Enter a vaild name . . .")
            name = input("Enter Your name => ")
        age = input("Enter Your age => ")
        while not age:
            print("[bold red]     [-] Plsese Enter a vaild age . . .")
            age = input("Enter Your age => ")
        job = input("Enter Your job => ")
        while not job:
            print("[bold red]     [-] Plsese Enter a vaild job . . .")
            job = input("Enter Your job => ")

        task_data.append({'name': name, 'age': age, 'job': job + "\n----------"})
        
        retry = input('want add data? (yes or no) => ')
        while retry not in ['yes', 'no']:
            print("[bold red]     [-] Plsese Enter a (yes or no) . . .")
            retry = input('want add data? (yes or no) => ')

        if retry == 'yes':
            number_retry += 1
            clear()
            print("This Retry Number =>", number_retry)
            continue
        else:
            None
        
            

        
        print("\n      [green]---------- Tasks ----------\n")
        choice = input("want mult-task or singel-task => ").lower()
        while not choice or choice not in ['mult-task', 'singel-task']:
            print("[bold red]     [-] Plsese Enter a vaild choice . . .")
            choice = input("want mult-task or singel-task => ")

        if choice == "mult-task":
            clear()
            for td in task_data:
                task.append(asyncio.create_task(tasks(td['name'], td['age'], td['job'])))
            result = await asyncio.gather(* task)
            for i in result:
                for k, v in i.items():
                    print(f'[bold yellow]{k}: {v}')
            break
        else:
            clear()
            for td in task_data:
                result = await tasks(td['name'], td['age'], td['job'])
                for k, v in result.items():
                    print(f'[bold yellow]{k}: {v}')
            break

if __name__ == "__main__":
    asyncio.run(main())
