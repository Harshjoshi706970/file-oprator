import os 
import datetime


def C_journal(fname,entry):
    with open(fname,"a") as f:
        f.write(entry)
    
def read_journal(fname):
    try:
        with open("journal.txt") as f:
            print(f.readline())
    except Exception:
        print("creat journal first")

def search(fname,keyword):
    entry = read_journal(fname)
    matching_entries= [a for keyword in fname]

    return matching_entries

def delet_entry(fname):
    os.remove("journal.txt")




print ('Welcome to personal journal MAnager!')

while True:
    print ('select your option ')

    print('1.Add new Entry')
    print('2.view all Entry')
    print('3.Search for an Entry')
    print('4.Delete All Entries')
    print('5.Exit')

    option=int(input('Enter your option'))

    match option:
        case 1:#Add new Entry
            entry=input('Enter your entry here:')
            C_journal("journal.txt",entry)
            print("Entry Added ")
            pass

        case 2:#view all Entry
            x=datetime.datetime.now()
            print(x)
            a=read_journal("journal.txt")
            if a:
                for i in a:
                    print(a)
            

        case 3:#Search for an Entry
            keyword=input('Enter keyword here')
            matching_entries = search("journal.txt", keyword)
            


        case 4:#Delete All Entries
            a=delet_entry("journal.txt")
            a
            print("entry deleted")

        case 5:#Exit
            print("thank you")
        
            break

        case _:
            print("Enter valid choice")