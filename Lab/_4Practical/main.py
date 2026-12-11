# Fun Terminal Status Alert
# Demonstration of external Python packages

import cowsay
import emoji
import humanize
import datetime

from art import text2art


# Function to display welcome alert using cowsay
def show_welcome():

    print("\n--- Welcome Alert ---")

    cowsay.cow("Welcome to Python Programming!")

    print("Welcome alert displayed successfully!")


# Function to display decorative text using art
def show_art():

    print("\n--- Decorative Text Alert ---")

    message = text2art("PYTHON")

    print(message)


# Function to display emoji status message
def show_emoji():

    print("\n--- Emoji Status Alert ---")

    message = emoji.emojize(
        "Task Completed Successfully! :check_mark_button:"
    )

    print(message)

    message = emoji.emojize(
        "Keep Learning Python! :rocket:"
    )

    print(message)

    message = emoji.emojize(
        "Shining :star:"
    )

    print(message)


# Function to display human-readable information
def show_humanized_info():

    print("\n--- Humanized Status Information ---")

    # Display a formatted number
    total_students = 100000

    print(
        "Total Students:",
        humanize.intcomma(total_students)
    )

    # Display a human-readable large number
    print(
        "Total Students in Words:",
        humanize.intword(total_students)
    )

    # Display the current date and time
    current_time = datetime.datetime.now()

    print(
        "Current Time:",
        current_time.strftime("%d-%m-%Y %H:%M:%S")
    )

    # Display a relative time message
    past_time = current_time - datetime.timedelta(days=35)

    print(
        "Last Updated:",
        humanize.naturaltime(past_time)
    )


# Function to display all alerts
def show_all_alerts():

    show_welcome()
    show_art()
    show_emoji()
    show_humanized_info()


# Main program
while True:

    print("\n================================")
    print("       FUN TERMINAL ALERT")
    print("================================")

    print("1. Welcome Alert (cowsay)")
    print("2. Decorative Text (art)")
    print("3. Emoji Status (emoji)")
    print("4. Humanized Information (humanize)")
    print("5. Display All Alerts")
    print("6. Exit")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        show_welcome()

    elif choice == "2":

        show_art()

    elif choice == "3":

        show_emoji()

    elif choice == "4":

        show_humanized_info()

    elif choice == "5":

        show_all_alerts()

    elif choice == "6":

        print("\nThank you for using Fun Terminal Alert!")

        break

    else:

        print("\nInvalid choice! Please select between 1 and 6.")