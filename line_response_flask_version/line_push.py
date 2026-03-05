from linebot import LineBotApi
from linebot.models import TextSendMessage
import sys

#機器人Token
class_for_access_token = {'【學生住宿類】': '3s0Wy6hfIxcIpDwBnmbmBnOJgZhmwPPthBA7IvjgATJGSgXPps5kZDl9agW2K/AbPnJapFi/lmVDpGEX20BYrAJMNj9PbQvnCH4dUELi9Sofx0Pi/ucWug4BpqkuXuSuvQADWeVIWvfkXGBCQ9zmVAdB04t89/1O/w1cDnyilFU=',
                          '【資訊類】': '2E43Hd/AEd7i87ULx9sI798I6BTTckcP52Aeny99hOstwS78hqmnwqR3u/vRUcvdOL/7hCYlADHE98ovOZhulmyh5SkUndocuS9qC3p8WoqEka6hp298TZPckwQnAlbaXqwG/8g0J432Xkq4/MW0QgdB04t89/1O/w1cDnyilFU=',
                          '【總務類】': 'E3DR1tcOMd2z+ETYdC590muXph0LPORfD9HuP9jQ+q3+w7NnSUXkO76fcQBfs3K/nwepnM0P6/ztMsD4nTkY1Xan7N6YmyzjIgCzCBkRGxcybQppdrKKYSGjCy68OJczasqrfy0Vr0ycVqzDFnbYowdB04t89/1O/w1cDnyilFU=',
                          '【生活輔導類】': '3Q5tedbb+5W3avV5MSW/Klbht4PSUtUOS1NA8eOyGIUYJAOwksue/gjh43OrXz1S7YnJTQftXHTpkZYhpHcVklKx8xEiSteZrICH94MLV7s5gG1xx6ZhUowzpnlDsFAmvgkbWqd+z4ZPFfLxvjVzYQdB04t89/1O/w1cDnyilFU=',
                          '【衛生保健類】': 'eAQztUauLvhcjpIcSn39g5auMTEaPwGSRfjLmcTEg/nfYxHhhEv8H4/zNK0Vid4PWOkpoiOhSaywe63ROzj+1bCDzgTFN/0LeGiu+bIEyy7tYZ0X71SApPFE/Vwo6NaaBaWcOIOHOdPLBbmfDRa6KAdB04t89/1O/w1cDnyilFU=',
                          '【教務類】': '6900/9tmi+ueIABPGJbsWaymkJf7cgZ8qfhG/Ilu24i0kOPbK55ZDCjnv1vjxc6stLkDySAFxWx8kDt2u6lhHYpV4cKOe1oaAISwEX7Nw5Pv4wuIr/p9L8IJLtfMN4O+3IlF7lI9Vr+gBkJAFM1bvAdB04t89/1O/w1cDnyilFU=',
                          }
#工作人員ID
class_for_uid = {'【學生住宿類】': 'U0bb74be2f49c206bba7ed737f1433df3',
                 '【資訊類】': 'U0bb74be2f49c206bba7ed737f1433df3',
                 '【總務類】': 'U0bb74be2f49c206bba7ed737f1433df3',
                 '【生活輔導類】': 'U0bb74be2f49c206bba7ed737f1433df3',
                 '【衛生保健類】': 'U0bb74be2f49c206bba7ed737f1433df3',
                 '【教務類】': 'U0bb74be2f49c206bba7ed737f1433df3'
                }

line_bot_api = LineBotApi(class_for_access_token[sys.argv[2]])
line_bot_api.push_message(class_for_uid[sys.argv[2]],[TextSendMessage('【重大事件!!】\n' + sys.argv[1])])