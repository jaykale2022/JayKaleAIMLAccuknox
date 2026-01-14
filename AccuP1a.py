import json
from fastapi import Body, FastAPI, Request
import httpx
from pydantic import BaseModel
import sqlite3
sqlconn=sqlite3.connect('model.db')
cursor=sqlconn.cursor()
# cursor.execute('create table Books(Title varchar(20), Author varchar(20), publication_year int(20));')
Rest=FastAPI()
class Book(BaseModel):
    title:str
    author:str
    year:int


@Rest.get('/apibook')
async def home(request:Request):
  
  url=f"https://openlibrary.org/search.json?q=harry potter&fields=title,author_name,first_publish_year&limit=5"  
  async with httpx.AsyncClient() as client:
        response = await client.get(url)
        data=response.json()
        d=dict(data)
        print(type(d))
        js=[]
        for a in d["docs"]:
           t0=str(a["author_name"])
           t1=str(a["title"] )
           t2=int(a["first_publish_year"] )
        #    t=tuple(t0,t1,t2)    
        #    T=[t0,t1,t2]   
           cursor.execute('insert into Books(Title , Author , publication_year)  values(?,?,?)',(t0,t1,t2))
      
        # for i in js.keys():
           
        # print(data.get("docs",{}).get("first_publish_year"))
    
#   i[][0],i['author_name'][0],i['first_publish_year'][0]
  cursor.execute("select * from Books ;")

  users=cursor.fetchall()
  for user in users: 
   print( user,"\n" )