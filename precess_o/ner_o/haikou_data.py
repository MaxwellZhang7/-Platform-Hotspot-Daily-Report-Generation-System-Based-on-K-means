import pandas as pd
import json
def precess_data():
    haikou_data=pd.read_excel('../../upload/12345.xlsx',usecols  = [4])
    print(len(haikou_data))
    for row in haikou_data.iterrows():
        # print(row[1]['事项标题'])
        a=list(row[1]['事项标题'])
        for i in a:
            with open('../DJM/123.txt','a',encoding='utf-8') as f:
                f.write(i)
                f.write(' O O') 
                f.write('\n') 
        with open('../DJM/123.txt','a',encoding='utf-8') as f:
                f.write('\n') 