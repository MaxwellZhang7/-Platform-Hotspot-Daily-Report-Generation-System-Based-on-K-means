#!/usr/bin/env python
# coding: utf-8


import os
from sentence_transformers import SentenceTransformer
import numpy as np
import pandas as pd
import scipy
from tqdm import tqdm
import json

os.environ['KMP_DUPLICATE_LIB_OK'] = 'True'  # 可能是由于是MacOS系统的原因


class Huaao_Data:
    def __init__(self, filename1, filename2): #filename1是csv文件路径，filename2是生成的json文件路径
        self.filename1 = filename1
        self.filename2 = filename2
    def json_res(self):
        queries = [
            '健康码',
            '核酸检测',
            '疫情防控',
            '新冠疫苗',
            '挪车服务',
            '堵路',
            '移车',
            '咨询',
            '物业',
            '区委会',
            '噪音扰民',
            '车辆违停',
            '积水',
            '违章停放',
            '停水停电',
            '开发商',
            '占道经营',
            '拖欠工资',
            '劳动维权',
        ]
        # model_name = '/root/zhg/12345/precess/ner_o0/bert'
        model_name = 'hfl/chinese-bert-wwm'
        model = SentenceTransformer(model_name)
        query_embeddings = model.encode(queries)

        pd.set_option('display.max_columns', None)
        pd.set_option('display.max_rows', None)
        np.set_printoptions(threshold=1e6)
        # datas = pd.read_csv("/Users/zhangjiacheng/Desktop/副本海口12345 06月18-19日 - v2.csv")
        datas = pd.read_csv(self.filename1)
        sentences = list(datas['事项标题'])
        # sentences = [
        #     '咨询是否可以返琼及来琼隔离防控措施',
        #     '防护与就医问题',
        #     '海南健康一码通相关问题',
        #     '灵山镇海榆大道113号有车辆堵路需要挪车',
        #     '万达广场维也纳酒店门口有车辆堵路需要挪车',
        #     '椰海大道碧海丹城地下车库有车辆堵路需要挪车',
        #     '宝源花园小区中宝源物业服务期限到期不撤场',
        #     '华东大厦物业要求住宅业主承担电力耗损费用和在架空层违建不合理',
        #     '滨海大道15号国信大厦23楼住户空调管滴水物业未解决',
        #     '恒大文化旅游城楼下进岛国际举办开业仪式播放高音喇叭扰民',
        #     '下贤二村润禾公寓一楼麻将馆有人打麻将扰民',
        #     '大园路源安隆广场二楼凯诗酒吧噪音扰民',
        #     '得胜沙路一带积水严重',
        #     '龙华路积水影响通行',
        #     '和平桥路段积水',
        #     '椰林路整条路段有车辆违停',
        #     '文明东路路段有车辆违停',
        #     '大英路路段有车辆违停'
        # ]
        sentence_embeddings = model.encode(sentences)

        res = []
        for sentence, sentence_embedding in zip(sentences, sentence_embeddings):
            distances = scipy.spatial.distance.cdist([sentence_embedding], query_embeddings, "cosine")[0]
            results = zip(range(len(distances)), distances)
            results = sorted(results, key=lambda x: x[1])
            res.append([sentence, queries[results[0][0]], 1 - results[0][1]])

        # filename = '华傲数据相似度匹配.json'
        # with open(filename, 'w', encoding='utf-8') as file_obj:
        #     json.dump(res, file_obj, ensure_ascii=False, indent=4)
            # print("\nSentence:", sentence)
            # print("Top most similar query:")
            # print(queries[results[0][0]], "(Cosine Score: %.4f)" % (1 - results[0][1]))
        huaao = []
        huaao = res
        for i in range(len(huaao)):
            if huaao[i][2] <= 0.69:
                huaao[i][1] = '其他'
            if '开发商' in huaao[i][0]:
                huaao[i][1] = '开发商'
            elif '物业' in huaao[i][0]:
                huaao[i][1] = '物业'
            elif '积水' in huaao[i][0]:
                huaao[i][1] = '积水'
            elif '占道经营' in huaao[i][0]:
                huaao[i][1] = '占道经营'
            elif '垃圾' in huaao[i][0]:
                huaao[i][1] = '垃圾堆积'
            if '???' == huaao[i][1]:
                if '工资' in huaao[i][0]:
                    huaao[i][1] = '拖欠工资'
                else:
                    huaao[i][1] = '其他'
        with open(self.filename2, 'w', encoding='utf-8') as file_obj:
            json.dump(huaao, file_obj, ensure_ascii=False, indent=4)
            
# huaaodata = Huaao_Data('/root/zhg/12345/precess/out_data/1235.csv', '/root/zhg/12345/precess/class1.json')
# huaaodata.json_res()