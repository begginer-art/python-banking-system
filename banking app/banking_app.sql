create database banking_app;
Use banking_app;
create table accounts(
	account_id Char(36) primary key ,
    owner varchar(100) not null,
    balance decimal(12,2) not null default 0.00,
    password_hash VARCHAR(255) NOT NULL,
    created_at timestamp default current_timestamp,
    check(balance>=0)
    );
create table transactions(
	transaction_id bigint auto_increment primary key,
    transaction_type enum ('deposit','withdraw','transfer') not null ,
    amount decimal(12,2) not null ,
    sender_id char (36) null,
    receiver_id char (36) null,
    time_of_transaction timestamp default current_timestamp,
    foreign key (sender_id) references accounts(account_id),
    foreign key (receiver_id) references accounts(account_id),
    check(amount>0),
    account_id char(36) null,
	constraint fk_transaction_account
	foreign key (account_id)	
    references accounts(account_id),
    constraint chk_transaction_accounts
	check(
    (
    transaction_type in ('deposit','withdraw')
    AND account_id is not null
    AND sender_id is null 
    AND receiver_id is null )
    OR
    (
    transaction_type = 'transfer'
    AND account_id is null
    AND sender_id is not null 
    AND receiver_id is not null )
    )
    );
  
