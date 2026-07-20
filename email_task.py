"""
Starting template for creating an email simulator program using
classes, methods, and functions.

This template provides a foundational structure to develop your own
email simulator. It includes placeholder functions and conditional statements
with 'pass' statements to prevent crashes due to missing logic.
Replace these 'pass' statements with your implementation once you've added
the required functionality to each conditional statement and function.

Note: Throughout the code, update comments to reflect the changes and logic
you implement for each function and method.
"""

# --- OOP Email Simulator --- #

# --- Email Class --- #
# Create the class, constructor and methods to create a new Email object.
class Email:
# Initialise the instance variables for each email.
    def __init__(self,email_address,subject_line,email_content):
        self.email_address = email_address
        self.subject_line = subject_line
        self.email_content = email_content
        self.has_been_read = False
# Create the 'mark_as_read()' method to change the 'has_been_read'
    def mark_as_read(self):
# instance variable for a specific object from False to True.
        self.has_been_read = True

# --- Functions --- #
# Build out the required functions for your program.

def populate_inbox():
    # Create 3 sample emails and add them to the inbox list.
    email1 = Email("chris.badenhorst@aiqos.io","hello world", "Hello to the world")
    email2 = Email("chris@northwind.digital","HR invoice","Please find invoice attached")
    email3 = Email("chris@gmail.com","Question","How much wood would a wood chuck chuck if a wood chuck could chuck wood?")

    inbox.extend([email1,email2,email3])
    return inbox


def list_emails(inbox):
    # Create a function that prints each email's subject line
    # alongside its corresponding index number,
    # regardless of whether the email has been read.
    print("\nHere is a list of emails in your inbox:")
    for index, email in enumerate(inbox):
        print(f"{index} {email.subject_line}")


def read_email(inbox,index):
    # Create a function that displays the email_address, subject_line,
    # and email_content attributes for the selected email.
    # After displaying these details, use the 'mark_as_read()' method
    # to set its 'has_been_read' instance variable to True.
    print(f"{inbox[index].email_address}")
    print(f"{inbox[index].subject_line}")
    print(f"{inbox[index].email_content}")
    Email.mark_as_read(inbox[index])


def view_unread_emails(inbox):
    # Create a function that displays all unread Email object subject lines
    # along with their corresponding index numbers.
    # The list of displayed emails should update as emails are read.
    print("Unread emails:")
    for index, email in enumerate(inbox):
        if email.has_been_read == False:
            print(f"{index} {email.subject_line}")


# --- Lists --- #
# Initialise an empty list outside the class to store the email objects.
inbox = []

# --- Email Program --- #

# Call the function to populate the inbox for further use in your program.
inbox = populate_inbox()

# Fill in the logic for the various menu operations.

# Display the menu options for each iteration of the loop.
while True:
    user_choice = input(
                """\nWould you like to:
        1. Read an email
        2. View unread emails
        3. Quit application

        Enter selection: """
            )

    try:
        user_choice = int(user_choice)

    except ValueError:
        print("Oops - incorrect input.")

    if user_choice == 1:
        email_count = len(inbox) - 1
        if email_count > 0:
            list_emails(inbox)
            while True:
                email_choice = input(f"\nEnter email index of email to read from 0 to {email_count}\n")
                try:
                    email_choice = int(email_choice)
                    if email_choice < 0 or email_choice > email_count:
                        print("Oops - incorrect input.")
                    else:
                        print("")
                        already_read = inbox[email_choice].has_been_read
                        read_email(inbox,email_choice)
                        if not already_read:
                            print(f"\nEmail from {inbox[email_choice].email_address} marked as read.\n")
                        break
                except ValueError:
                    print("Oops - incorrect input.")
        else:
            print("\nThere are no emails in your inbox.\n")

    elif user_choice == 2:
        print("")
        view_unread_emails(inbox)
        
    elif user_choice == 3:
        # Add logic here to quit application.
        print("\nGood-bye!\n")
        break

    else:
        print("Oops - incorrect input.")
