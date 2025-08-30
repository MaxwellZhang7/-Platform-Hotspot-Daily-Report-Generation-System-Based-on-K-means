import pandas as pd
import json
def convert_data_to_ner(in_path,out_path):
    haikou_data=pd.read_excel(in_path,usecols  = [4],engine='openpyxl')
    print(len(haikou_data))
    for row in haikou_data.iterrows():
        # print(row[1]['事项标题'])
        a=list(row[1]['事项标题'])
        for i in a:
            with open(out_path,'a',encoding='utf-8') as f:
                f.write(i)
                f.write(' O O') 
                f.write('\n') 
        with open(out_path,'a',encoding='utf-8') as f:
                f.write('\n') 