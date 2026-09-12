from datetime import datetime

date_format="%d-%m-%Y"
CATEGORIES={"I":"Income","E":"Expense" }
def get_date(prompt, allow_default=False):

    date_str = input(prompt)

    # If Enter is pressed and default is allowed
    if allow_default and not date_str:
        return datetime.today().strftime(date_format)

    try:
        # Convert string to datetime
        valid_date = datetime.strptime(date_str, date_format)

        # Convert datetime back to string
        return valid_date.strftime(date_format)

    except ValueError:
        print("Invalid date format. Please enter dd-mm-yyyy format.")
        return get_date(prompt, allow_default)

    
def get_amount():
    try:
        amount=float(input("Enter the amount: "))
        if amount<=0:
            raise ValueError("Amount must be a non negative zero value")
        return amount 
    except ValueError as e :
        print(e)
        return get_amount()
    

def get_category():
    category=input("Enter the category 'I' for income or 'E' for Expense : ").upper()
    if category in CATEGORIES:
        return CATEGORIES[category]
    print("invalid category,Please enter 'I' for incoem or 'E' for expense.")

    return get_amount()



def get_description():
    return input("Enter a description (optional)")

