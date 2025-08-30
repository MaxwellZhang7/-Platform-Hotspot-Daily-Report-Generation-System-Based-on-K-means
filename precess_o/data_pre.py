import xlrd
readfile = xlrd.open_workbook(r"../upload/12345.xlsx")
print(readfile)

# for row in haikou_data.iterrows():
for row in readfile.iterrows():
    # print(row[1]['事项标题'])
    a=list(row[1]['事项标题'])
    for i in a:
    # new_data["text"]=a
    # print(new_data)
    # json_str = json.dumps(new_data)
    # with open('/home/dujinming/lebert1/dev.json', 'w',encoding='utf-8') as json_file:
    #     json_file.write(json_str,ensure_ascii=False)
        with open('./DJM/haikou.txt','a',encoding='utf-8') as f:
            f.write(i)
            f.write(' O O') 
            f.write('\n') 
    with open('./DJM/haikou.txt','a',encoding='utf-8') as f:
            f.write('\n') 