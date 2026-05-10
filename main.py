import json
import random
import string
from pathlib import Path

class Bank:
    database ="data.json"
    data=[]
    
    try:
        if Path(database).exists():
            with open(database) as fs:
                 try:
                    data = json.load(fs)
                 except json.JSONDecodeError:
                    data = []
                
            
                
        else:
            print("no such file exists")
    except Exception as err:
        print(f'an exception occured as {err}')
    @classmethod    
    def __update(cls):
        with open(cls.database,'w') as fs:
            json.dump(Bank.data,fs,indent=4)   
    @classmethod
    def __accountgenerate(cls):
        alpha = string.ascii_uppercase + string.digits
        return ''.join(random.choices(alpha, k=10))

       
    
    
               
    def createaccount(self):
        info={
            "name":input("enter your name :"),
            "age":int(input("enter your age :")),
            "gender":input("enter your gender :"),
            "email":input("enter your email:"),
            "accountno.": Bank.__accountgenerate(),
            "pin": int(input("enter your pin: ")),
            "balance":0
            
            }
        if info['age']<18 or len(str(info['pin']))<4:
            print('sorry yrr nhi ban paayega account ')
        else:
            print('Ho gya yrr create tera account')
            for i in info:
                print(f"{i} : {info[i]}")
            print("check ur info bro/bro's sister ")
            
            Bank.data.append(info)
            Bank.__update()
                
    def depositmoney(self):
        accountno =input ("please tell your account no :")
        pin = int(input('please tell your pin :'))
        
        
    
        userdata= [i for i in Bank.data if i['accountno.']==accountno and i['pin']==pin]
        
        if  not userdata:
            print('sorry no record found')
            
            
        else:    
            amount=int(input("enter the amount you want to deposit :"))
            if amount > 1000000 or amount<0:
              print ('sorry the amount cant be deposit')
            
            else: 
                userdata[0]['balance']+=amount
                Bank.__update()
                print('amount deposited successfully')  
    def withdrawmoney(self):
        accountno =input ("please tell your account no :")
        pin = int(input('please tell your pin :'))
        userdata= [i for i in Bank.data if i['accountno.']==accountno and i['pin']==pin]
        
        if  not userdata:
            print('sorry no record found')
        else:
            amount=int(input("enter the amount u want to withdraw"))
            if userdata[0]['balance']<amount:
                print('Nikal yaha se paise nahi hai tere account me ')
            else: 
                userdata[0]['balance']-=amount
                Bank.__update() 
                print('successfully withdrawn money')
    def checkingbalance(self):
        accountno =input ("please tell your account no :")
        pin = int(input('please tell your pin :'))
        userdata= [i for i in Bank.data if i['accountno.']==accountno and i['pin']==pin]
        
        if not userdata:
            print('Pehle account to khol le ') 
        else:
            print(f'your balance : {userdata[0]["balance"]}') 
    def details(self):
        accountno =input ("please tell your account no :")
        pin = int(input('please tell your pin :'))
        userdata= [i for i in Bank.data if i['accountno.']==accountno and i['pin']==pin]
        
        if not userdata:
            print('Pehle account to khol le ')
        else:
            print(userdata[0])
    def deleteaccount(self):
        accountno =input ("please tell your account no :")
        pin = int(input('please tell your pin :'))
        userdata= [i for i in Bank.data if i['accountno.']==accountno and i['pin']==pin]
        
        if not userdata:
            print('Pehle account to khol le ')
            
        else:
            check = input("press y if you actually want to delete the account or press n")
            if check == 'n' or check == "N":
                print("bypassed")
            else:
                index = Bank.data.index(userdata[0])
                Bank.data.pop(index)
                print("account deleted successfully ")
                Bank.__update()
                       
               
    
    
            
                                  


                    
print("press 1 for creating an account ")
print("press 2 for Depositing money")
print("press 3 for withdrawing money")
print("press 4 for checking balance")
print("press 5 for details of account holder")
print("press 6 for deleting account ")

check = int(input("tell your response : "))
if check ==1:
       user= Bank() 
       user.createaccount()        
if check ==2:
       user =Bank()
       user.depositmoney()
if check ==3:
       user =Bank()
       user.withdrawmoney()
if check ==4:
       user =Bank()
       user.checkingbalance()      
if check ==5:
       user =Bank()
       user.details()
if check ==6:
       user =Bank()
       user.deleteaccount()     
                       