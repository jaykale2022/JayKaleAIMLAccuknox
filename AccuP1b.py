import json
from matplotlib import pyplot as plt
import pandas as pd
from fastapi import Body, FastAPI, Request
from fastapi.responses import StreamingResponse
import httpx
from pydantic import BaseModel
import sqlite3
sqlconn=sqlite3.connect('model.db')
cursor=sqlconn.cursor()
Rest=FastAPI()


@Rest.get('/apiscores')
async def home(request:Request):
  url=f"https://gist.githubusercontent.com/kevin336/acbb2271e66c10a5b73aacf82ca82784/raw/employees.csv"
  async with httpx.AsyncClient() as client:
        # response = await client.get(url)
        # response.raise_for_status()
        df= pd.read_csv(url)
        # df=pd.DataFrame(df1)
        print(list(df["gender"]))
        print(list(df["reading score"]))
        print(list(df["writing score"]))
        r=df["reading score"].mean()
        race=df["race/ethnicity"]
        m=df["math score"].mean()
        w=df["writing score"].mean()
        index=["r"]
        # ax = df.plot.bar(x=r, y=m, rot=0)
        df1 = pd.DataFrame({'reading score': r,
                   'math score': m, 'writing score':w},index=index)
        ax = df1.plot.bar(rot=0)
        plt.show()
        # buf = io.BytesIO()
        # plt.savefig(buf, format='png')
        # plt.close(fig)