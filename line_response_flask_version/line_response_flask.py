from flask import Flask, request, abort, render_template
from firebase import firebase
from datetime import datetime
import json, openai
from linebot.exceptions import InvalidSignatureError
from linebot import LineBotApi, WebhookHandler
from linebot.models import MessageEvent, TextMessage, ImageMessage, AudioMessage, StickerMessage, TextSendMessage, FlexSendMessage
from langchain_community.llms import Ollama
import base64
from io import BytesIO
from PIL import Image
from flask import Flask, render_template, jsonify,redirect ,url_for, session
import os, pymysql
from IPython.display import HTML, display
from concurrent.futures import ThreadPoolExecutor
import subprocess

openai.api_type = "azure"
openai.api_base = "https://0620-1.openai.azure.com/"
openai.api_version = "2023-03-15-preview"
openai.api_key = "d8f0312b2e7b46a3b5d123f838d6119e"
line_bot_api = LineBotApi('08rtWIUPl8SZMRb4tPv7noglQWImuVsS50bDLetaBBXCwAAZYHgesZ95XksBZYXZvFOcQoYq7rVkJfOjFEOcC4VHzY0YCGGRCibd3Bd/ETK45UEK3vqOi6+8FqE6Tf6ZvN9TQAWwFLaBjKfvtnVuvAdB04t89/1O/w1cDnyilFU=')
handler = WebhookHandler('7bb9466cc25160a3622b9de272aa9115')
fb_url = "https://project-2158277428209626560-default-rtdb.firebaseio.com/" #chen-jian-ming's firebase
fb = firebase.FirebaseApplication(fb_url, None)
label_for_class= {'網路': "【資訊類】", '交通': "【總務類】", '餐廳': "【總務類】", '公共財': "【總務類】", '兵役': "【生活輔導類】", '請假': "【生活輔導類】", '宿舍': "【學生住宿類】", '環境衛生': "【衛生保健類】", '課務': "【教務類】", '學校信箱': "【教務類】", "無法分類": "【無法分類】"}
jsonfile_for_class = {'網路': "internet.json", '交通': "traffic.json", '餐廳': "restaurant.json", '公共財': "public_property.json", '請假': "dayoff.json", '宿舍': "dormitory.json", '環境衛生': "environmental_health.json", '課務': "coursework.json"}
urgent_button = json.load(open('urgent_button.json','r',encoding='utf-8'))
class_button = json.load(open('flex.json','r',encoding='utf-8'))
with open('confirm_msg_button.json', 'r', encoding='utf-8') as file:
    confirm_msg_button_data = json.load(file)

def convert_to_base64(pil_image):
    buffered = BytesIO()
    pil_image.save(buffered, format="PNG")
    img_str = base64.b64encode(buffered.getvalue()).decode("utf-8")
    return img_str

def plt_img_base64(img_base64):
    image_html = f'<img src="data:image/jpg;base64,{img_base64}" />'
    display(HTML(image_html))

def realtime_database_init(uid, Msgcontent):
    data = {
        'status': 'Urgent',
        'Executing': '1',
        'Msg_ID': 'None',
        'Urgent': '',
        'Asking': '0',
        'Msg_content': Msgcontent,
        'Msg_class': '',
    }
    fb.put('/Topic/', str(uid), data)

def read_json(jsonfile, msg):
    jsonFile = open(jsonfile,'r')
    example = jsonFile.read()
    example = json.JSONDecoder().decode(example)
    example.append({"role": "user", "content": msg})
    response = openai.ChatCompletion.create(
        engine="GPT35turbo",
        messages = example
    )
    return response['choices'][0]['message']['content']

def Identify_and_Ask(msg, category):
    reply_for_class = {
        '網路': '\n已知該所在網路出現問題，我們會盡快處理!!', '交通': '\n已知該交通問題，我們會盡快處理!!',
        '餐廳': '\n已知該餐廳問題，我們會盡快處理!!', '公共財': '\n已知該所在公共財問題，我們會盡快處理!!',
        '請假': '\n已知該請假問題，我們會盡快處理!!', '宿舍': '\n已知該所在出現問題，我們會盡快處理!!',
        '環境衛生': '\n已知該問題，我們會盡快處理!!', '課務': '\n已知該問題，我們會盡快處理!!'
    }
    condition = ''
    reply = label_for_class[category] + '\n'+ msg

    def add_questions(reply, msg, condition):
            separator = '\n=====分隔線====='
            reply += separator
            i1 = msg.rfind(':未提供')
            while i1 != -1:
                i2 = msg[:i1].rfind('\n') + 1
                question = '\n請問' + msg[i2:i1] + '為何?'
                condition += msg[i2:i1] + ":"
                reply += question
                i1 = msg[:i2].rfind(':未提供')                
            return reply, condition
    
    if ':未提供' in msg:
        reply, condition = add_questions(reply, msg, condition)  
    else:
        reply += reply_for_class[category]
    print("Condition:", condition)
    return reply, condition

def getforclass(timearr, classarr, msgarr, msgIDarr):
    url = "https://project-2158277428209626560-default-rtdb.firebaseio.com/"
    fb = firebase.FirebaseApplication(url, None)
    data = fb.get('/Topic/Allmsg', None)
    if (data != None):
        for i in data.items():
            date = i[0][0:2] + '/' + i[0][2:4] + '/' + i[0][4:6] + '/' + i[0][6:8] + ':' + i[0][8:10] + ':' + i[0][10:12]
            timearr.append(date)
            classarr.append(i[1]["Class"])
            msgarr.append(i[1]["Content"])
            msgIDarr.append(i[1]["Msg_ID"])

def getformain(classarr, msgarr,msgIDarr,timearr,finisharr):
    mapping_tuple = ((1, '學生住宿類'), (2, '總務類'), (3, '生活輔導類'), (4, '教務類'), (5, '衛生保健類'), (6, '資訊類'))

    conn = pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="12345678",
        db="software_and_hardware_topics",
        charset="utf8",
    )

    with conn.cursor() as cursor:
        sql = "SELECT * FROM all_msg where 1"
        cursor.execute(sql)
        result = cursor.fetchall()

        for i in result:
            msgarr.append(i[2])
            msgIDarr.append(i[7])#
            timearr.append(i[3])##
            for j in mapping_tuple:
                if j[0] == i[1]:
                    classarr.append(j[1])
            finisharr.append(i[8])

def confirm_msg_data(todatabase, uid, event):
    confirm_msg_button_data['body']['contents'][2]['contents'][0]['contents'][0]['text'] = todatabase
    with open(uid + '.json', 'w', encoding='utf-8') as file:
        json.dump(confirm_msg_button_data, file, ensure_ascii=False, indent=4)
    FlexMessage = json.load(open(uid + '.json','r',encoding='utf-8'))
    with ThreadPoolExecutor() as executor:
        futures = [
            executor.submit(fb.put, '/Topic/', str(uid) + '/Confirm_content', todatabase),
            executor.submit(fb.put, '/Topic/', str(uid) + '/status', 'end_msg'),
            executor.submit(fb.put, '/Topic/', str(uid) + '/Executing', '0'),
        ]
        for future in futures:
            future.result()
    os.remove(uid + '.json')
    line_bot_api.reply_message(event.reply_token, FlexSendMessage('flex', FlexMessage))

app = Flask(__name__)

@app.route("/callback", methods=['POST'])
def callback():
    signature = request.headers['X-Line-Signature']
    body = request.get_data(as_text=True)
    try:
        handler.handle(body, signature)
    except InvalidSignatureError:
        abort(400)
    return 'OK'

@handler.add(MessageEvent)
def handle_message(event):
    try: 
        uid = event.source.user_id
        mid = event.message.id
        d = (datetime.now().strftime("%y%m%d%H%M%S"))

        if fb.get('/Topic/', uid + '/Executing') == '1':
            if isinstance(event.message, TextMessage): #文字事件
                if event.message.text == '00000000': #強制停止
                    fb.delete('/Topic/', uid)
                    line_bot_api.reply_message(event.reply_token, TextSendMessage(text='對話已終止，請重新提問!!'))
                    return
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text = '傳送訊息過於頻繁，請等待機器人回覆後再傳送'))
            return
        fb.put('/Topic/', uid + '/Executing', '1')
        user_data = fb.get('/Topic/', uid)
        status = user_data.get('status')
        
        if isinstance(event.message, TextMessage): #文字事件
            if event.message.text == '00000000': #強制停止
                fb.delete('/Topic/', uid)
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text='對話已終止，請重新提問!!'))
                return
            content = event.message.text

        elif isinstance(event.message, ImageMessage):
            if fb.get('/Topic/', uid + '/Urgent') == None:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text='請先選擇急迫性及問題類別後再補充圖片!'))
                fb.put('/Topic/', uid + '/Executing', '0')
                return
            if fb.get('/Topic/', uid + '/Msg_class') == 'none':
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text='請先選擇問題類別後再補充圖片!'))
                fb.put('/Topic/', uid + '/Executing', '0')
                return
            fb.put('/Topic/', uid + "/Msg_ID", mid)
            message_content = line_bot_api.get_message_content(mid)
            path = 'C:\\Users\\csie\\Desktop\\line_response_flask_version\\line_response_flask_version\\static\\picture\\' + f'{mid}.jpg'
            with open(path, 'wb') as fd:
                fd.write(message_content.content)
            bakllava = Ollama(model="bakllava")
            pil_image = Image.open(path)
            image_b64 = convert_to_base64(pil_image)
            plt_img_base64(image_b64)
            llm_with_image_context = bakllava.bind(images=[image_b64])
            text = llm_with_image_context.invoke("what happened in this picture?") #"What is happening in the picture?"

            response = openai.ChatCompletion.create(
                engine="GPT35turbo",
                messages = [
                    {"role": "system", "content": "你是一名專業的文本摘要專家以及翻譯大師!"},
                    {"role": "user", "content": "將以下內容翻譯成繁體中文後進行摘要: " + content}
                ]
            )
            content = response['choices'][0]['message']['content']
    
        elif isinstance(event.message, AudioMessage):
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text='目前不支援語音事件喔，請重新傳送!'))
            fb.put('/Topic/', uid + '/Executing', '0')
            return
        
        elif isinstance(event.message, StickerMessage):
            line_bot_api.reply_message(event.reply_token, TextSendMessage(text='目前不支援貼圖事件喔，請重新傳送!'))
            fb.put('/Topic/', uid + '/Executing', '0')
            return

        if status == None: #急迫性選擇
            realtime_database_init(uid, content)
            fb.put('/Topic/', uid + '/Executing', '0')
            line_bot_api.reply_message(event.reply_token, FlexSendMessage('flex', urgent_button))

        elif status == 'Urgent': #類別選擇
            if content not in ['急迫', '非急迫']:
                fb.put('/Topic/', uid + '/Executing', '0')
                line_bot_api.reply_message(event.reply_token, FlexSendMessage('flex', urgent_button))
                return
            with ThreadPoolExecutor() as executor:
                futures = [
                    executor.submit(fb.put, '/Topic/', str(uid) + '/Urgent', content),
                    executor.submit(fb.put, '/Topic/', str(uid) + '/Msg_class', 'none'),
                    executor.submit(fb.put, '/Topic/', str(uid) + '/status', 'class'),
                    executor.submit(fb.put, '/Topic/', str(uid) + '/Executing', '0')
                ]
                for future in futures:
                    future.result()
            line_bot_api.reply_message(event.reply_token, FlexSendMessage('flex', class_button))
            return
        
        elif status == 'class': #首則訊息
            Msg_content = fb.get('/Topic/', uid + '/Msg_content')

            if content not in ['網路', '交通', '餐廳', '公共財', '兵役', '請假', '宿舍', '環境衛生', '課務', '學校信箱', "不確定"]:
                fb.put('/Topic/', uid + '/Executing', '0')
                line_bot_api.reply_message(event.reply_token, FlexSendMessage('flex', class_button))
                return
            
            if content == '不確定':
                response = read_json('classification.json', Msg_content)
                Msg_class = fb.put('/Topic/', uid + '/Msg_class', response)
            else:
                Msg_class = fb.put('/Topic/', uid + '/Msg_class', content)
            
            if Msg_class in ['兵役', '請假', '學校信箱']: #特殊類別處理
                if len(Msg_content) < 3:
                    fb.delete('/Topic/', uid)
                    line_bot_api.reply_message(event.reply_token, TextSendMessage(text = '請具體描述您的問題，謝謝!'))
                    return
                else:
                    response = Msg_content
                    reply = '已知該問題，我們會盡快處理!!'
            elif Msg_class in ['網路', '交通', '餐廳', '公共財', '宿舍', '環境衛生', '課務']: #一般類別處理
                response = read_json(jsonfile_for_class[Msg_class], Msg_content)
                reply,condition = Identify_and_Ask(response, Msg_class)
                Msg_content = fb.put('/Topic/', uid + '/Msg_content', user_data.get('Msg_content') + ',' + condition)
                print(condition)
            else:  #無法分類處理
                fb.delete('/Topic/', uid)
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text = '請具體描述您的問題，謝謝!'))
                return

            if response.find('未提供') == -1:
                # confirm_msg_data(response, uid, event)
                confirm_msg_data(label_for_class[Msg_class] + '\n'+ response, uid, event)
            else:
                with ThreadPoolExecutor() as executor:
                    futures = [
                        executor.submit(fb.put, '/Topic/', str(uid) + '/Msg_content', Msg_content),
                        executor.submit(fb.put, '/Topic/', str(uid) + '/status', 'first_msg'),
                        executor.submit(fb.put, '/Topic/', str(uid) + '/Executing', '0'),
                    ]
                    for future in futures:
                        future.result()
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reply))

        elif status == 'first_msg': #追問
            asking_number = fb.put('/Topic/', uid + '/Asking', str(int(user_data.get('Asking')) + 1))
            Msg_content = fb.put('/Topic/', uid + '/Msg_content', user_data.get('Msg_content') + content)
            Msg_class = user_data.get('Msg_class')
            response = read_json(jsonfile_for_class[Msg_class], Msg_content)
            reply,condition = Identify_and_Ask(response, Msg_class)
            Msg_content = fb.put('/Topic/', uid + '/Msg_content', Msg_content + ',' + condition)
            if asking_number == '3' or reply.find('未提供') == -1:
                # confirm_msg_data(response, uid, event)
                confirm_msg_data(label_for_class[Msg_class] + '\n'+ response, uid, event)
            else:
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text=reply))
                fb.put('/Topic/', uid + '/Executing', '0')

        elif status == 'end_msg': #確認內容
            if content == '正確':
                if user_data.get('Urgent') == '急迫':
                    print('!')
                    subprocess.run(["python", "line_push.py", user_data.get('Confirm_content'), label_for_class[user_data.get('Msg_class')]])
                Msg_id = user_data.get('Msg_ID')
                data = {
                    'Content': user_data.get('Confirm_content'),
                    'Class': label_for_class[user_data.get('Msg_class')],
                    'Msg_ID': Msg_id if Msg_id != 'None' else 'None'
                }
                fb.put('/Topic/Allmsg/', d, data)
                fb.delete('/Topic/', uid)
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text='感謝您使用本服務，已將此問題回報給相關單位。如果還有其他的問題，歡迎隨時聯繫我們，我們很樂意為您提供幫助！'))
            else:
                fb.delete('/Topic/', uid)
                line_bot_api.reply_message(event.reply_token, TextSendMessage(text='對話已刪除，請重新提問!'))
        
    except Exception as e:
        line_bot_api.reply_message(event.reply_token, TextSendMessage(text = '請具體描述您的提問內容，謝謝!'))
        fb.delete('/Topic/', uid)
        print(e)
        
@app.route('/classification')
def classification():
    timearr = []
    classarr = []
    msgarr = []
    msgIDarr = []
    getforclass(timearr, classarr, msgarr, msgIDarr)
    return render_template('classification.html', timearr=timearr, classarr=classarr, msgarr=msgarr, msgIDarr=msgIDarr)

@app.route('/ToMySQL', methods=['POST'])
def receive_data():
    received_data = request.get_json()
    # print(receive_data)
    
    conn = pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="12345678",
        db="software_and_hardware_topics",
        charset="utf8",
    )

    for k in range(len(received_data['key1'])):
        if received_data['key4'][k] == '1': continue
        
        d = received_data['key1'][k]
        msg = received_data['key2'][k]
        
        msgID = received_data['key5'][k] if received_data['key5'][k] != 'None' else ''

        #以下部分擷取關鍵字
        # response = openai.ChatCompletion.create(
        #     engine="GPT35turbo",
        #     messages=[{"role": "system", "content": "你是一位專業文本分析師，請將user的訊息取出三個關鍵字並以'|'隔開。"},#回答內容僅包含關鍵字且不可有多餘文字與空格
        #               {"role": "user", "content": msg}]
        # )

        # keywordstr = response['choices'][0]['message']['content']
        # print(keywordstr)
        # keywordstr = keywordstr.replace(" ", "")
        # keywordarr = keywordstr.split('|')

        with conn.cursor() as cursor:
            # sql = "SELECT * FROM keyword where 1"
            # cursor.execute(sql)
            # result = cursor.fetchall()
            # searcharr = [0, 0, 0]


            # for i in range(3):
            #     for j in result:
            #         if keywordarr[i] == j[1]:
            #             searcharr[i] = 1
            #             break

            # for i in range(3):
            #     if searcharr[i] == 0:
            #         sql = "INSERT INTO keyword (keyword) VALUES (%s)"
            #         cursor.execute(sql, keywordarr[i])
            #         conn.commit()

            # sql = "SELECT * FROM keyword where 1"
            # cursor.execute(sql)
            # result = cursor.fetchall()

            # insertkeywordid = []
            # for i in keywordarr:
            #     for j in result:
            #         if i == j[1]:
            #             insertkeywordid.append(j[0])

            mapping_tuple = ((1, '學生住宿類'), (2, '總務類'), (3, '生活輔導類'), (4, '教務類'), (5, '衛生保健類'), (6, '資訊類'))
            classID = 0
            for j in mapping_tuple:
                if received_data['key3'][k].find(j[1]) != -1:
                    classID = j[0]

            sql = "INSERT INTO all_msg (classID, content, time, keyword1, keyword2, keyword3, msgID) VALUES (%s, %s, %s, %s, %s, %s, %s)"
            cursor.execute(sql, (classID, msg, d, '1', '2', '3', msgID))
            conn.commit()
            
    conn.close()

    url = "https://project-2158277428209626560-default-rtdb.firebaseio.com/"
    fb = firebase.FirebaseApplication(url, None)
    fb.delete('/Topic/Allmsg', '')


    response_data = {'status': 'success'}
    return jsonify(response_data)

app.secret_key = '1234aaa'  # 必須設置 secret_key 來使用 session
@app.route("/login", methods=["GET", "POST"])
def login():
    conn = pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="12345678",
        db="software_and_hardware_topics",
        charset="utf8",
    )

    with conn.cursor() as cursor:
        sql = "SELECT * FROM `login`"
        cursor.execute(sql)
        result = cursor.fetchall()
    
    stored_password = result[0][0]
    # 使用者透過表單提交登入資訊
    if request.method == "POST":
        entered_password = request.form.get("password")
        selectedCategory = request.form.get("selectedCategoryText")        
        print(selectedCategory)
        # 檢查使用者輸入的密碼是否正確
        if (entered_password == stored_password) | (selectedCategory == 'Student'):
            session['logged_in'] = True  # 設置 session 為已登入狀態
            return redirect(url_for("home",selectedCategory=selectedCategory))  # 登入成功，重定向到 login 函數
    # 預設顯示登入頁面
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop('logged_in', None)
    return redirect(url_for("login"))

@app.after_request
def add_header(response):
    # 禁止瀏覽器快取頁面
    response.headers['Cache-Control'] = 'no-store, no-cache, must-revalidate, post-check=0, pre-check=0, max-age=0'
    response.headers['Pragma'] = 'no-cache'
    response.headers['Expires'] = '0'
    return response

@app.route("/")
@app.route("/<selectedCategory>",methods=["GET", "POST"])
def home(selectedCategory=None):
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    classarr = []
    msgarr = []
    msgIDarr = []
    timearr = []
    finisharr = []
    
    getformain(classarr, msgarr, msgIDarr, timearr, finisharr)
    return render_template('main_page.html', classarr=classarr, msgarr=msgarr, msgIDarr=msgIDarr, timearr=timearr,finisharr=finisharr,selectedCategory=selectedCategory)

@app.route('/change_finish', methods=['POST'])
def get():
    re_finish = request.values['re_finish']
    print(re_finish)
    check, time = re_finish.split(',')
    conn = pymysql.connect(
        host="127.0.0.1",
        port=3306,
        user="root",
        password="12345678",
        db="software_and_hardware_topics",
        charset="utf8",
    )
    with conn.cursor() as cursor:
        if(check == '✔'):
            sql = f"UPDATE `all_msg` SET `finish` = %s WHERE `time`= %s"    
            cursor.execute(sql, ('',time))
        else:
            sql = f"UPDATE `all_msg` SET `finish` = %s WHERE `time` = %s"             
            cursor.execute(sql, ('✔',time))
        conn.commit()
        conn.close()
    return jsonify('已收到你的請求!')

if __name__ == "__main__":
    app.run(debug=True, port=8000)