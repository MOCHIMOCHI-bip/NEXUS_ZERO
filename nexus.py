
import os
import time

def banner():
    os.system("clear")
    print("""
  _   _ _____  ____  _   _ ____  
 | \ | | ____|/ ___|| | | / ___| 
 |  \| |  _|  \___ \| | | \___ \ 
 | |\  | |___  ___) | |_| |___) |
 |_| \_|_____||____/ \___/|____/

       NEXUS ZERO v1.0
       ANDROID MINI LAB
    """)

def menu():
    print("[1] Bluetooth Module")
    print("[2] Wi-Fi Module")
    print("[3] NFC Module")
    print("[4] Device Information")
    print("[5] System Status")
    print("[0] Exit")

def main():
    while True:
        banner()
        menu()

        choice = input("\nNEXUS@ZERO > ")

        if choice == "1":
            print("\nBluetooth module: Coming soon")
        elif choice == "2":
            print("\nWi-Fi module: Coming soon")
        elif choice == "3":
            print("\nNFC module: Coming soon")
        elif choice == "4":
            print("\nAndroid device information")
            os.system("uname -a")
        elif choice == "5":
            print("\nNEXUS ZERO is ONLINE")
        elif choice == "0":
            print("\nSystem shutdown...")
            break
        else:
            print("\nInvalid command")

        input("\nTekan ENTER untuk kembali...")

if __name__ == "__main__":
    main()


