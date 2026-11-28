import mysql.connector 
import logging
from validators import option_validator
from bank import (
    get_account,Bank,BankAccount,get_money_amount,get_id,get_history,get_name)

logging.basicConfig(
    filename='banking_app.log',
    level=logging.ERROR,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
def main():
    def confirmation_logic(opertaion):
        if opertaion == 'transfer': 
            confirmation=str(input(
                                f'''
            Transfer summary
            {'-'*width}
            Recipient: {get_account(receiver_id)[0]}
            Account ID: {receiver_id}
            Amount: {transfer_amount}\n'''

                                f'Do you want to procede with this transaction?\n'
                                f'1. Yes\n'
                                f'2. No\n'
                                f'{'-'* width}\n'
                                f'Please confirm your transaction by picking number "1" or cancel the transaction by picking number "2".\nYour choice: '))
            return confirmation      
    def handle_error(error):
        if isinstance(error , (ValueError,LookupError)):
            print(f"Error: {error}")
        elif isinstance(error, RuntimeError):
            print(f"Warning: {error}")
        elif isinstance(error , mysql.connector.Error):
            logging.exception("Database Error")
            print(f"A database error occureed. Please try again!")
        else:
            logging.exception("Unexpected application error")
            print("An unexpected error occurred has happend. Please try again.")
    while True:
        text= 'PYTHON BANKING APP'
        width = 50
        print('='*width)
        print(f"{text:^{width}}")
        print('='*width)
        print()
        print(f'''1. Create an account\n2. Log in\n3. Exit''')
        print()
        print()
        option = option_validator()
        
            
        print()
        print()
        if option =='3':
            print(f"Thank you for using our app.")
            break
        elif option == '2':
            loged_in = False
            while loged_in is False:
                account_id = input(f'Please enter your Account ID or 0 to return to the main menu!\nAccount ID: ')
                if account_id == '0':
                    print("\nReturning to main menu...")
                    break
                try:
                    account_info = get_account(account_id)
                    account_in_use = BankAccount(*account_info)
                    loged_in = True
                except(ValueError,LookupError,RuntimeError,mysql.connector.Error)as e:
                    handle_error(e)
            if not loged_in:
                continue
            print()
            text = f'WELCOME, {account_in_use.owner.upper()} '
            while True:
                print(text.center(width,'='))
                print()
                print("1. Check balance\n2. Deposit money\n3. Withdraw money\n4. Transfer money\n5. Transaction history\n6. log out")
                print()
                option = option_validator()
                print()
                if option == '1':
                    print('='*width)
                    print(f"Your account balance is {account_in_use.balance}$")
                    print('='*width)
                    print()
                elif option == '2':
                    try:
                        deposit_amount = get_money_amount('Please enter the amount that you want to deposit!')
                        if deposit_amount is None:
                            print('Operation cancelled.')
                            continue
                        print('='*width)
                        print(account_in_use.deposit(deposit_amount))
                    except(ValueError,LookupError,RuntimeError,mysql.connector.Error)as e:
                        handle_error(e)
                    print('='*width)
                elif option == '3':
                    try:
                        withdraw_amount = get_money_amount('Please enter the amount that you want to withdraw!')
                        if withdraw_amount is None:
                            print('Operation cancelled')
                            continue
                        print('='*width)
                        print(account_in_use.withdraw(withdraw_amount)) 
                    except(ValueError,LookupError,RuntimeError,mysql.connector.Error)as e:
                        handle_error(e)
                    print('='*width)              
                elif option == '4':
                    try:
                        transfer_amount = get_money_amount('Please enter the amount that you want to transfer!')
                        if transfer_amount is None:
                            print('Operation cancelled')
                            continue
                        receiver_id = get_id('Please enter the Account ID of the receiver!')
                        if account_id == receiver_id:
                            print("You cannot transfer to yourself!")
                            continue
                        if receiver_id is None:
                            print('Operation cancelled')
                            continue
                        print('='*width)
                        transaction_approved = False
                        while transaction_approved is False:
                            confirmation = confirmation_logic('transfer')
                            if confirmation == '1':
                                print()
                                print(account_in_use.transfer(receiver_id,transfer_amount))
                                transaction_approved = True    
                                break
                            elif confirmation == '2':
                                print()
                                print("Transaction cancelled.")
                                break
                            else:
                                print()
                                print("Invalid option.")
                    except(ValueError,LookupError,RuntimeError,mysql.connector.Error)as e:
                        handle_error(e)
                            
                elif option == '5':
                    try:
                        account_in_use.show_history()
                    except(ValueError,LookupError,RuntimeError,mysql.connector.Error)as e:
                        handle_error(e)
                elif option == '6':
                    print("Logging off ... ")
                    break
                else:
                    print('Please enter a number from the list below')
                print('='*width)    


        elif option == '1':

            try:
                    owner_name = get_name()
                    if owner_name is None:
                        print('Operation cancelled')
                        continue
                    account_in_use = Bank().create_account(owner_name)
                    print('='*width)
                    text='account created successfully!'
                    print(text.upper().center(width))
                    print('='*width)
                    print()
                    print(f'Welcome, {account_in_use.owner}!')
                    print()
                    print('Your account has been created successfully.')
                    print()
                    print(f'Account ID: {account_in_use.account_id}')
                    print()
                    print('Please keep youe Account ID safe. You will need it to log in to youe account.')
                    print()
                    print('='*width)
                    print()

                    continue
            except(ValueError,LookupError,RuntimeError,mysql.connector.Error)as e:
                    handle_error(e)
        else:
            print('Please enter a number from the list below')
if __name__=="__main__":
    main()