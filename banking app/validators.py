import uuid
from decimal import Decimal
import re
def validate_amount(amount):
     max_amount = Decimal('100000.00')
     if not isinstance(amount, Decimal) or not amount.is_finite():
        raise ValueError('Please enter valid amount!')
     if amount <= 0:
        raise ValueError('Please enter valid amount!')
     if amount.normalize().as_tuple().exponent < -2:
        raise ValueError('Amount cannot have more than 2 decimal places!')
     if amount> max_amount:
         raise ValueError(f'Amount cannot exceed {max_amount}!')
     return amount

def validate_name(owner):
     if not isinstance(owner, str) or not owner.strip():
        raise ValueError('Please enter valid name!')
     pattern = r'[A-Za-z]+ [A-Za-z]+'
     if not re.fullmatch(pattern , owner.strip()):
          raise ValueError('Please enter valid name!')
     return owner.strip()
def validate_balance(balance):
     if not isinstance(balance, Decimal) or not balance.is_finite():
        raise ValueError('Invalid balance detected!')
     if balance < 0:
        raise ValueError('Negative balance detected!')
     if balance.normalize().as_tuple().exponent < -2:
        raise ValueError('Balance cannot have more than 2 decimal places!')
     return balance
def validate_id(account_id):
     if not isinstance(account_id, str) or not account_id.strip():
          raise ValueError('Invalid account id detected!')
     try:
          id = uuid.UUID(account_id)
     except ValueError:
          raise ValueError('Invalid account id detected!')
     if account_id != str(id):
         raise ValueError('Invalid account id detected!')
     return account_id

def option_validator():
    
    while True:
          option=input(f'Choose an option: ')
          try:
               if not re.fullmatch(r'[1-9]',str(option).strip()):
                    raise ValueError('Please enter a number from the list below')
               return str(option).strip()
          except ValueError as e:
              print(e)
def validate_password(password):
    if not isinstance(password,str):
        raise ValueError('Password need to be a string')
    if len(password)<8:
        raise ValueError('Password is too short!')
    if ' ' in password:
        raise ValueError("Please make sure that you are not using any spaces in your password!")
    if len(password.encode('utf-8'))>72:
        raise ValueError('Password cannot exceed 72 bytes!')
    return password