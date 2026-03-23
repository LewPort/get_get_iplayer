#Get Get iPlayer

from os import system as shell
from sys import exit
import logo_maker

wishlist = []
logo = logo_maker.return_logo(('Get Get iPlayer', 'LewPort'))

def gather_user_wishlist():
    while True:
        wish = input("iPlayer URL>>> ")
        wishlist_entry_management(wish)

def print_wishlist():
    for n, item in enumerate(wishlist):
            print(f"{n}: {item}")
    print("\n")

def download_wishlist():
    command = "get_iplayer --get --force "
    for wish in wishlist:
        if len(wish) == 8:
            command += (f"--pid={wish}")
        else:
            command += wish
        shell(command)
    exit(0)
    

def wishlist_entry_management(wish):
    if wish.lower() == "go":
        download_wishlist()
    elif wish.lower() == "exit":
        exit(0)
    elif wish.lower()[:3] == "del":
        try:
            delete_index = int(wish[4:].strip(' '))
            delete_url = wishlist[delete_index]  
            del wishlist[delete_index]
            print_wishlist()
            print(f"{delete_url} removed.\n")
        except IndexError:
            print("Whoops, there's no entry with that number!")
        except ValueError:
            print("If you want to delete an entry you have to give a valid number, eg. del 7")

    else:
        wishlist.append(wish)
        print(f"{wish} added to wishlist.\n")
        print_wishlist()

print(f'''
{logo}
    -Paste an iPlayer URL and hit enter to queue the download. 
    -Type 'go' to execute the download list.
    -Type 'del n' where n is the list number/index to delete an entry.
    -Type 'exit' to exit.''')

gather_user_wishlist()                 

