import sys
import os
import subprocess
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'ner_o0'))
from data_pre import convert_data_to_ner
from ner_o0.test import *
from jc import Huaao_Data
from data_bac import data_hot_gen
import time
import pandas as pd 
### 这里是需要输入的参数：pre_in_path原始的excel文件、pre_out_path处理成ner可以识别的文件需要保存的地址
pre_in_path='/root/zhg/12345/precess/12345.xlsx'# 输入的最初是EXCEL文件
pre_out_path='/root/zhg/12345/precess/out_data/test.txt' # 前处理输出，ner输入
zjc_out_path='/root/zhg/12345/precess/out_data/class.json'#分类输出的类别文件，输入后处理文件
djm_in_path='/root/zhg/12345/precess/out_data/ner_out.txt'#ner输出的地址文件，输入后处理文件
result_path='/root/zhg/12345/precess/out_data/result.docx'#最终生成的docx文件
zjc_mid='/root/zhg/12345/precess/out_data/12345.csv'
###############
##数据前处理，将数据处理成NER能识别的格式
def haikou_hot(pre_in_path=pre_in_path,pre_out_path=pre_out_path,zjc_out_path=zjc_out_path,result_path=result_path,zjc_mid=zjc_mid):
    convert_data_to_ner(pre_in_path,pre_out_path)
    # subprocess.run(["cd /home/sda/xuce/DJM/precess/ner_o0  python test.py"],shell=True)
    # subprocess.run(["python test.py"],shell=True)
    cmd1 = "cd /root/zhg/12345/precess/ner_o0"
    cmd2 = "python test.py"
    cmd = cmd1 + " && " + cmd2
    # p=subprocess.Popen(cmd, shell=True)
    p=subprocess.run(cmd, shell=True)
    print('test over')
    read_file = pd.read_excel (pre_in_path)
    read_file.to_csv (zjc_mid, 
                    index = None,
                    header=True)
    print('readcsv over')
    huaaodata = Huaao_Data(zjc_mid, zjc_out_path)
    huaaodata.json_res()

    data_hot_gen(zjc_out_path, djm_in_path, result_path)
def result_docx(x1,filename):
    result_path= os.path.join( '/root/zhg/12345/static/' ,os.path.basename(filename)[:-5] + '.docx')
    haikou_hot(filename,pre_out_path,zjc_out_path, result_path,zjc_mid)

if __name__ == '__main__':
    haikou_hot(pre_in_path,pre_out_path,zjc_out_path,result_path,zjc_mid,)
    