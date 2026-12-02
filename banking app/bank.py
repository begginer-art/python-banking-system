import uuid
from decimal import Decimal
import re
from database import save_account,get_account,update_balance,transfer_money,get_history
from validators import (
    validate_amount,
    validate_balance,
    validate_id,
    validate_name,
    validate_password
)
import bcrypt
import pwinput


def get_money_amount(prompt):
     while True :
          
               money_amount = str(input(f'{prompt} (or type "cancel" to go back ): ').strip())
               if money_amount.lower() == 'cancel':
                    return None
               try:
                    pattern = r'[0-9]+(\.[0-9]{1,2})?'
                    if not re.fullmatch(pattern , money_amount.strip()):
                         raise ValueError('Please enter valid money amount!')
                    return validate_amount(Decimal(money_amount.strip()))
              
               except ValueError as error:
                    print(error)

def get_name():
     while True :
          
               owner = str(input('Enter your name!(or type "cancel" to go back ): ').strip())
               if owner.lower() == 'cancel':
                     return None 
               
               pattern = r'[A-Za-z]+ [A-Za-z]+'
               try:
                    if not re.fullmatch(pattern , owner.strip()):
                         raise ValueError('Please enter valid name!')
                    return validate_name(owner).strip()
               except ValueError as error:
                    print(error)
def get_id(prompt):
     while True:
               account_id = str(input(f'{prompt}(or type "cancel" to go back ): ').strip())
               if account_id.lower() == 'cancel':
                     return None 
               try:
                    return validate_id(account_id)
               except ValueError as e:
                    print(e)

def get_password():
     while True:
            user_password = pwinput.pwinput(prompt='Password: ',mask='*')
            if user_password.lower() == 'cancel':
                  return None
            try:
               return validate_password(user_password)
            except ValueError as e :
                  print(e)
def hash_password(password):
     try:
          password_hash=bcrypt.hashpw(password.encode('utf-8'),bcrypt.gensalt())
          return password_hash
     except ValueError as e :
           print(e)
class BankAccount():
     def __init__(self,owner,account_id,balance =Decimal('0.00')):
          self.owner = validate_name(owner)
          self.account_id = validate_id(account_id)
          
          self.__balance =validate_balance(balance)                             

          
     @property
     def balance(self):
          return self.__balance  

     def deposit(self,amount):
          account_id = self.account_id
          update_balance(account_id,amount,'deposit')
          try:
                    updated_balance = get_account(self.account_id)[2]
                    self.__balance = updated_balance
          except Exception:
                    raise RuntimeError('Deposit completed successfully, but the local balance could not be refreshed.')
          return f'{amount}$ has been added to {self.owner} account. Your new balance is {self.balance}$'
     
     def withdraw(self,amount):
         account_id = self.account_id
         update_balance(account_id ,amount , 'withdraw')
         try:
               updated_balance = get_account(self.account_id)[2]
               self.__balance = updated_balance
         except Exception:
               raise RuntimeError('Withdrawal completed successfully, but the local balance could not be refreshed.')
         return f'Withdrawal successful! Your new balance is {self.balance}$ '
     def transfer(self,receiver_id,amount):
         validate_amount(amount)
         if self.account_id == receiver_id:
              raise ValueError('You cannot transfer to yourself!')
         try:
              receiver_info = get_account(receiver_id)
         except LookupError:
              raise ValueError('Receiver account does not exist!')
         transfer_money(self.account_id,receiver_id,amount)
         try:
              updated_balance = get_account(self.account_id)[2]
              self.__balance = updated_balance
         except Exception:
              raise RuntimeError('Transfer completed successfully, but the local balance could not be refreshed.')
         return f'{amount}$ from your account was transferred to {receiver_info[0]}\nYour new balance is {self.balance}$'
     def show_history(self):
          history = get_history(self.account_id)
          if history==[]:
               print("This account doesn't have any transactions")
          else:
               for transaction in history:
                    result = f"Transaction ID: {transaction[0]}\n"
                    result +=f"Transaction Type: {transaction[1]}\n"
                    if transaction[1] == 'transfer in':
                        result+=f"From: {transaction[6]}\nAccount ID:{transaction[2]}\n"
                    elif  transaction[1] == 'transfer out':
                         result+=f"Sent to: {transaction[7]}\nAccount ID:{transaction[3]}\n"
                    result+=f"Amount: {transaction[4]}\n"
                    result+=f"Time of transaction: {transaction[5]}\n"
                    result+=f"-----------------------------------------"
                    print(f'{result}\n')

class Bank():


     def create_account(self,owner,account_pass):
          account_id = str(uuid.uuid4())
          account = BankAccount(owner,account_id)
          save_account(account_id,account.owner,hash_password(account_pass))
          return account
     def verify_login(account_id,password):
          return bcrypt.checkpw(password.encode('utf-8'),get_account(account_id)[3].encode('utf-8'))
          
     
     
     
    

                                   


