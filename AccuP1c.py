import json
from fastapi import Body, FastAPI, Request
import httpx
from pydantic import BaseModel
import sqlite3
sqlconn=sqlite3.connect('model.db')
cursor=sqlconn.cursor()



import pandas as pd
# cursor.execute('create table UserData(FIRST_NAME varchar(20), LAST_NAME  varchar(20), EMAIL varchar(20), PHONE varchar(20) ) ;')




file=f"C:/Users/Jay/Downloads/apibook.csv"
df=pd.read_csv(file)

# print(df.head())
for i  in range(len(df["EMPLOYEE_ID"])):
           t0=str(df["FIRST_NAME"][i])
           t1=str(df["LAST_NAME"][i] )
           t2=str(df["EMAIL"][i]  )
           t3=str(df["PHONE_NUMBER"][i] )
        #    t=tuple(t0,t1,t2)    
        #    T=[t0,t1,t2]   
           cursor.execute('insert into UserData(FIRST_NAME , LAST_NAME  , EMAIL , PHONE  )  values(?,?,?,?)',(t0,t1,t2,t3))
cursor.execute("select * from UserData ;")           
users=cursor.fetchall()
for user in users:
 print(f"{user} \n")