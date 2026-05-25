#!/usr/bin/env python
# coding: utf-8

# In[2]:

import streamlit as st

#get_ipython().system('jupyter nbconvert --to script Bank.ipynb')


# In[3]:


class Bank_v1():
    bank_name = 'SBI'
    bank_branch = 'Hyderabad'
    bank_roi = 7
    
    def __init__(self, n, a, ac, b):
        self.name = n
        self.age = a
        self.account = ac
        self.balance = b
    
    def customer_details(self):
        print(f'Name of the customer: {self.name}')
        print(f'Age of the customer: {self.age}')
        print(f'Customer Account: {self.account}')
        print(f'Customer Balance: {self.balance}')
    
    @classmethod
    def bank_details(cls):
        print(f'Bank Name: {cls.bank_name}')
        print(f'Bank Branch: {cls.bank_branch}')
        print(f'Bank ROI: {cls.bank_roi}')


class Bank_v2(Bank_v1):
    bank_manager = 'Rishi'
    bank_number = 12345678
    
    def __init__(self, n, a, ac, b, pin):
        super().__init__(n, a, ac, b)
        self.pin = pin
    
    @classmethod
    def bank_details(cls):
        super().bank_details()
        print(f'Bank Manager is {cls.bank_manager}')
        print(f'Bank Number is {cls.bank_number}')


class Bank_v3(Bank_v2,Bank_v1):
    bank_branch = "Vizag"
    bank_ifsc = 1234
    
    def __init__(self, n, a, ac, b, pin, ad):
        super().__init__(n, a, ac, b, pin)
        self.adhar = ad
    
    @classmethod
    def bank_details(cls):
        super().bank_details()
        print(f'Bank IFSC is {cls.bank_ifsc}')
    
    def customer_details(self):
        super().customer_details()
        print(f'Customer Adhar is {self.adhar}')

Ram = Bank_v3('Ram', 23, 2348695, 1234, 2356, 55689)
Ram.customer_details()
#print("\n" + "="*50 + "\n")
Ram.bank_details()

st.title("Bank Management System")

name = st.text_input("Enter Name")
age = st.number_input("Enter Age", min_value=1)
account = st.text_input("Enter Account Number")
balance = st.number_input("Enter Balance", min_value=0)

if st.button("Create Customer"):
    customer = Bank_v1(name, age, account, balance)

    st.write("### Customer Details")
    st.write("Name:", customer.name)
    st.write("Age:", customer.age)
    st.write("Account:", customer.account)
    st.write("Balance:", customer.balance)
