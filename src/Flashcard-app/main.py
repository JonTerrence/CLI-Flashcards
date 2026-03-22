from functions import *

def main():

    menu()

    while True:
        command = input("Enter command: ")

        if command == "1":
            new_flashcard()

        if command == "2":
            break


if __name__ == "__main__":
    main()