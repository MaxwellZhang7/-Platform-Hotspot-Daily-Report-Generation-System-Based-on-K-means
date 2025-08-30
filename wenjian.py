from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename
# from precess.main import haikou_hot
import os
import uuid
from manager import init_task
import shutil
# id = 0
app = Flask(__name__)
# ""文件保存的目录，要根据自己的文件结构做相应的调整，
# 若不指定目录，可以这样写f.save(f.filename)，这样就默认保存到当前文件夹下的根目录""
app.config['UPLOAD_FOLDER'] = './upload'

@app.route('/uploader',methods=['GET'])
def process_file():
    return render_template('upload.html')

@app.route('/uploader',methods=['POST'])
def uploader():
    if request.method == 'POST':
        f = request.files['file']
        print(request.files)
        x1 = str(uuid.uuid1())
        f.filename = x1 + '.xlsx'
        sename =secure_filename(f.filename)
        filename = os.path.join(app.config['UPLOAD_FOLDER'], sename)
        f.save(filename)
        #这一行生成uuid

        init_task(x1,filename)
        return '请耐心等待5-10分钟后,通过id查询结果文件：' + sename[:-5]

@app.route('/search',methods=['POST'])
def search():
    #取uuid，打开文件，报错误，返回文件
    #
    try:
        uuid = request.form.get('uuid')
        filename = uuid + '.docx'
        dir= '/root/zhg/12345/static/' + filename
        print('dir')
        if os.path.exists(dir):
            print('1')
            
            # shutil.copyfile(dir, '/root/zhg/12345/static/result.docx')
            # return "存在该文件，请点击'下载分析结果'下载文件"
            return send_file(dir,as_attachment=True)
        else:
            print('0')
            return "没有该文件,或未生成文件请耐心等待几分钟"
    except Exception as e:
        print(e)
        return None

if __name__ == '__main__':
   app.run(host='0.0.0.0',port=5000)
