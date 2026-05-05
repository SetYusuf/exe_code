
import time # Import the time module for delays

# This is another example Python script.
# Save this content to a file named 'study_file.py' on your local machine,
# preferably in the same directory as your other scripts, e.g., 'D:\Data\exe'.

def new_app_main():
    GREEN = '\033[92m' # Green text
    WHITE = '\033[0m'  # White text (reset color)
    RESET = '\033[0m'  # Reset color

    print("This is my second application!")
    print("It was created from study_file.py.\n")

    message = "You just got hacked thanks >:D"

    # Spam the message for 10 seconds with alternating colors
    start_time = time.time()
    spam_duration = 10 # seconds
    print_count = 0
    while time.time() - start_time < spam_duration:
        if print_count % 2 == 0:
            print(f"{GREEN}{message}{RESET}")
        else:
            print(f"{WHITE}{message}{RESET}")
        print_count += 1
        time.sleep(0.01) # Small delay to make it visible and control rate

    # ASCII art for BOOM
    boom_art = [
        "",
        "\\\\|||| ||////",
        "\\\\|||| ||////",
        "",
        "   BBBB   OOOO   OOOO  MM   MM",
        "   B   B O    O O    O M M M M",
        "   BBBB  O    O O    O M  M  M",
        "   B   B O    O O    O M     M",
        "   BBBB   OOOO   OOOO  M     M "
       
        "\n \\\\|||| ||//// \n ",
        
        " \n GG end of your computer \n",
        "\\\\|||| ||////",
                 
    ]

    print(f"\n{GREEN}") # Print BOOM in green
    for line in boom_art:
        print(line)
    print(f"{RESET}\n")

    # Wait for 5 seconds before closing
    time.sleep(5)

if __name__ == "__main__":
    new_app_main()