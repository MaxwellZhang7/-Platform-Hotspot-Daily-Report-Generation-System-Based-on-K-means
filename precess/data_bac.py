from dataclasses import dataclass
from time import process_time_ns
from unittest import result
import pandas as pd
import json
def data_hot_gen(zjc_in_path,djm_in_path,result_path):
    countries=['北京','天津','上海','重庆','河北','山西','辽宁','吉林','黑龙江','江苏','浙江','安徽','福建','江西','山东',
    '河南','湖北','湖南','广东','四川','贵州','云南','陕西','甘肃','青海','台湾','内蒙','广西','西藏','宁夏','新疆','香港','澳门',
    "石家庄","太原","呼和浩特","沈阳","长春","哈尔滨","南京","杭州","合肥","唐山","大同","包头","大连","吉林","齐齐哈尔","无锡",
    "宁波","芜湖","秦皇岛","阳泉","乌海","鞍山","四平","牡丹江","徐州","温州","蚌埠","邯郸","长治","赤峰","抚顺","辽源","佳木斯","常州","绍兴",
    "淮南","邢台","晋城","呼伦贝尔","本溪","通化","大庆","苏州","湖州","马鞍山","保定","通辽","丹东","白山","伊春","南通","嘉兴",
    "淮北","张家口","忻州","乌兰察布","锦州","白城","鸡西","连云港","金华","铜陵","承德","吕梁","鄂尔多斯","营口市","松原","鹤岗","淮安","衢州","安庆",
    "沧州","晋中","西安","深圳","三亚"
    ]
    with open(djm_in_path,"r",encoding='utf-8') as f:
        result=[]
        s=''
        l=[]
        count=0
        rows=f.readlines()
        for row in rows:
            if 'O B-Ns' in row or 'O I-Ns'in row:
                s+=row[0]
            elif 'O O' in row and len(s)>0:
                l.append(s)
                s=''
            elif 'O O' in row:
                s=''
            if row=='\n':
                flag=0
                for i in range(len(l)):
                    flag=0
                    for country in countries:
                        if country in l[i]:
                            l[i]='None'
                            break                    
                if len(l)>1:
                    idx=0
                    length=len(l[0])
                    for i in range(len(l)):
                        if len(l[i])>length:
                            idx=i
                            length=len(l[i])
                    if length<2:
                        a='None'
                        result.append(a)
                        continue
                elif len(l)==0:
                    l.append('None')
                    idx=0
                elif len(l)!=0 and len(l[0])<3:
                    l=[]
                    l.append('None')
                    idx=0
                else:
                    idx=0
                result.append(l[idx])
                l=[]
                
    #统计各个类别的数量
    from collections import Counter
    fre=Counter()
    move_car_num=0
    COVID_num=0
    Violation_num=0
    noise_num=0
    Property_num=0
    stop_num=0

    jkm=0
    hsjc=0
    yqfk=0
    xgym=0

    with open(zjc_in_path,'r',encoding='utf-8') as load_f:
        load_dict = json.load(load_f)

        for i in range(len(load_dict)):
            if load_dict[i][1]=='健康码' or load_dict[i][1]=='核酸检测' or load_dict[i][1]=='疫情防控' or load_dict[i][1]=='新冠疫苗':
                COVID_num+=1
                if load_dict[i][1]=='健康码':
                    jkm+=1
                if load_dict[i][1]=='核酸检测':
                    hsjc+=1
                if load_dict[i][1]=='疫情防控':
                    yqfk+=1
                if load_dict[i][1]=='新冠疫苗':
                    xgym+=1
                
            if load_dict[i][1]=='挪车服务' or load_dict[i][1]=='堵路' or load_dict[i][1]=='移车':
                move_car_num+=1
            if load_dict[i][1]=='咨询' or load_dict[i][1]=='物业' or load_dict[i][1]=='区委会':
                Property_num+=1
            if load_dict[i][1]=='噪音扰民':
                noise_num+=1
            if  load_dict[i][1]=='车辆违停':
                Violation_num+=1
            if  load_dict[i][1]=='停水停电':
                stop_num+=1
            s=''
            a='存在'
            s+=result[i]
            s+=a
            s+=load_dict[i][1]
            s+='问题'
            fre[s]+=1
        
    sort_fre=sorted(fre.items(),key=lambda x:x[1],reverse=True)
    move_car_result=[]
    COVID_result=[]
    Violation_result=[]
    Property_result=[]
    stop_result=[]
    result1=["疫情防控问题","核酸检测问题","健康码问题","新冠疫苗问题"]
    result11=[yqfk,hsjc,jkm,xgym]
    result2=[]
    result3=[]
    result4=[]
    result5=[]
    result6=[]
    for i in sort_fre:
        if 'None' in i[0] or '其他问题' in i[0]:
            continue
        # print(i)
        if '挪车服务' in i[0] or '堵路' in i[0] or '移车' in i[0] :
            result2.append(i)
            flag+=1
        if flag>=3:
            break
    flag=0
    for i in sort_fre:
        if 'None' in i[0] or '其他问题' in i[0]:
            continue
        # print(i)
        if '噪音扰民' in i[0]:
            result3.append(i)
            flag+=1
        if flag>=3:
            break
    flag=0
    for i in sort_fre:
        if 'None' in i[0] or '其他问题' in i[0]:
            continue
        # print(i)
        if '咨询' in i[0] or '物业' in i[0] or '区委会' in i[0]:
            result4.append(i)
            flag+=1
        if flag>=3:
            break
    flag=0
    for i in sort_fre:
        if 'None' in i[0] or '其他问题' in i[0]:
            continue
        # print(i)
        if '车辆违停' in i[0]:
            result5.append(i)
            flag+=1
        if flag>=3:
            break
    flag=0
    for i in sort_fre:
        if 'None' in i[0] or '其他问题' in i[0]:
            continue
        # print(i)
        if '停水停电' in i[0]:
            result6.append(i)
            flag+=1
        if flag>=3:
            break
    # move_car_num=0
    # COVID_num=0
    # Violation_num=0
    # noise_num=0
    # Property_num=0
    # stop_num=0
    # 生成word文档
    import docx
    
    file = docx.Document()            # 创建内存中的word文档对象
    file.add_heading(u'新冠肺炎问题 {}   {:.2f}%'.format(COVID_num,(COVID_num/len(load_dict))*100), 2)     #直接添加标题
    for i in range(len(result1)):
        file.add_paragraph('{} {}'.format(result1[i],result11[i]))
    file.add_heading(u'挪车服务问题 {}   {:.2f}%'.format(move_car_num,(move_car_num/len(load_dict))*100), 2)     #直接添加标题
    for i in range(len(result2)):
        file.add_paragraph('{} {}'.format(result2[i][0],result2[i][1]))
    file.add_heading(u'违章停放问题 {}   {:.2f}%'.format(Violation_num,(Violation_num/len(load_dict))*100), 2)     #直接添加标题
    for i in range(len(result5)):
        file.add_paragraph('{} {}'.format(result5[i][0],result5[i][1]))
    file.add_heading(u'噪音扰民问题 {}   {:.2f}%'.format(noise_num,(noise_num/len(load_dict))*100), 2)     #直接添加标题
    for i in range(len(result3)):
        file.add_paragraph('{} {}'.format(result3[i][0],result3[i][1]))
    file.add_heading(u'物业服务问题 {}   {:.2f}%'.format(Property_num,(Property_num/len(load_dict))*100), 2)     #直接添加标题
    for i in range(len(result4)):
        file.add_paragraph('{} {}'.format(result4[i][0],result4[i][1]))
    file.add_heading(u'停水停电问题 {}   {:.2f}%'.format(stop_num,(stop_num/len(load_dict))*100), 2)     #直接添加标题
    for i in range(len(result6)):
        file.add_paragraph('{} {}'.format(result6[i][0],result6[i][1]))
    file.save(result_path)


# data_hot_gen('/root/zhg/12345/precess/out_data/class.json','/root/zhg/12345/precess/out_data/test.txt','/root/zhg/12345/static/result.docx')
        

        

            
