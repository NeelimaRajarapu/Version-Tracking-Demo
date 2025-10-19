create or replace table customers (
  customer_id number autoincrement start 1 increment 1 primary key,
  customer_name varchar(100) not null,
  signup_date date default current_date
);
