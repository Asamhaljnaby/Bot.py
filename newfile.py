#------------------------------------
# - Done Coding By Hso @ii33cc
# - Libaray Usd In Code requests,telebot,os,random,binascii,uuid,re,threading,SignerPy
# - It date programmer 2025-5-15
#------------------------------------
import os
try:
    import telebot
except:
    os.system("pip install telebot")
    os.system("cls"if os.name=="nt"else"clear")
try:
    import requests
except:
    os.system("pip install requests")
    os.system("cls"if os.name=="nt"else"clear")
import random
import binascii
import os
import uuid 
import re
import threading
try:
    from SignerPy import sign, get
except:
    os.system("pip install SignerPy")
    os.system("cls"if os.name=="nt"else"clear")
from os import urandom
tt=0
ses={}
ch="@QEQQ6"#Username  Chanell
banned_users=[]
token="7841811835:AAF3q8qqu08hALxmt-Cn7JdsgiMcpe6cl1k"#bot Toekn
ADMIN_ID="8197104189"
def save_user(user_id):
    try:
        with open("users.txt", "r") as file:
            users = file.read().splitlines()
    except FileNotFoundError:
        users = []

    if str(user_id) not in users:
        with open("users.txt", "a") as file:
            file.write(f"{user_id}\n")
def checkT(message,session):
    url = 'https://api16-normal-c-alisg.tiktokv.com/passport/account/info/v2/?scene=normal&multi_login=1&account_sdk_source=app&passport-sdk-version=19&os_api=25&device_type=A5010&ssmix=a&manifest_version_code=2018093009&dpi=191&carrier_region=JO&uoo=1&region=US&app_name=musical_ly&version_name=7.1.2&timezone_offset=28800&ts=1628767214&ab_version=7.1.2&residence=SA&cpu_support64=false&current_region=JO&ac2=wifi&ac=wifi&app_type=normal&host_abi=armeabi-v7a&channel=googleplay&update_version_code=2018093009&_rticket=1628767221573&device_platform=android&iid=7396386396296286392&build_number=7.1.2&locale=en&op_region=SA&version_code=200705&timezone_name=Asia%2FShanghai&cdid=f61ca549-c9ee-450b-90da-8854423b74e7&openudid=3e5afbd3f6dde322&sys_region=US&device_id=7296396296396396393&app_language=en&resolution=576*1024&device_brand=OnePlus&language=en&os_version=7.1.2&aid=1233&mcc_mnc=2947'
    headers={'Host': 'api16-normal-c-alisg.tiktokv.com', 'Cookie': 'sessionid='+session,'Accept-Encoding': 'gzip, deflate',
'User-Agent': 'com.zhiliaoapp.musically/2022107060 (Linux; U; Android 7.1.2; en_US; G011A; Build/N2G48H;tt-ok/3.10.0.2)'}
    ress = requests.get(url,headers=headers)
 #   print(ress.json())
    if '"session expired, please sign in again"' in ress.text:
        bot.send_message(message,'السيزن أيدي خطأ')
    else:
        bot.send_message(message,"جاري الغاء المتابعهم الحساب أنتظر..")
        ids = ress.json()["data"]["user_id"]
        user=ress.json()['data']['username']

        get_uid(ids,session,message) 
def get_uid(ids, session,message):
    while True :
        url = "https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/following/list/"
        params = {
            "offset": "0",
            "user_id": ids,
            "count": f"200",
            "source_type": "1",
            "max_time": "0",
            "request_tag_from": "h5",
        #    "sec_user_id": "MS4wLjABAAAA1oBLcqGkLhgFj9thzyyOBI942OOO-lnV_7FbhBW4x50otUImwdTgGqYeqdRVgi3E",
            "manifest_version_code": "330802",
            "_rticket": "1746828408740",
            "app_language": "ar",
            "app_type": "normal",
            "iid": "7502076415295784711",
            "channel": "googleplay",
            "device_type": "RMX3941",
            "language": "ar",
            "host_abi": "arm64-v8a",
            "locale": "ar",
            "resolution": "1080*2290",
            "openudid": "4a4760153b7de268",
            "update_version_code": "330802",
            "ac2": "wifi",
            "cdid": "4161df3c-b766-4fb2-b1dc-06581806f1dc",
            "sys_region": "IQ",
            "os_api": "34",
            "timezone_name": "Asia/Baghdad",
            "dpi": "480",
            "carrier_region": "IQ",
            "ac": "wifi",
            "device_id": "7458734982867355141",
            "os_version": "14",
            "timezone_offset": "10800",
            "version_code": "330802",
            "app_name": "musically_go",
            "ab_version": "33.8.2",
            "version_name": "33.8.2",
            "device_brand": "realme",
            "op_region": "IQ",
            "ssmix": "a",
            "device_platform": "android",
            "build_number": "33.8.2",
            "region": "IQ",
            "aid": "1340",
            "ts": "1746828362"
        }
        headers = {
          'User-Agent': "com.zhiliaoapp.musically.go/330802 (Linux; U; Android 14; ar_IQ; RMX3941; Build/UKQ1.231108.001;tt-ok/3.12.13.2-alpha.68-quictest)",
          'Accept-Encoding': "gzip",
          'rpc-persist-pyxis-policy-v-tnc': "1",
          'x-tt-req-timeout': "90000",
          'sdk-version': "2",  
          'passport-sdk-version': "30990",
          'x-tt-ultra-lite': "1",
          'x-vc-bdturing-sdk-version': "2.3.2.i18n",
          'x-tt-store-region': "iq",
          'x-tt-store-region-src': "uid",
          'x-ladon': "VUXqN9fnkLf4MmTV6jROLu4bXTIQjnpGZj9ssQH9xcMf2N+9",
          'x-khronos': "1746828409",
          'x-argus': "KoC+Qf5xN94BdpIz3gtAlZVcR0bIkRKOLs9a40ksroru42HDg15GtXMN5GlDjvDRuh5asUEpjcfvcwVWPgMi6GTvl1KPTRsLUesUZcvM4UfRyHHA6b0/fjP3bua5lDmPlgqJg+UrpHaaLi12tA0HTt/fyLnlOAAqE81ccFcnm7084LUy5V5wCZn5+07xb4hcXLuw8i0poDuP/Z40z/bY6vlO1O+4JPSjWeGysIHyND1DLfZTQJNACqNB5Ww7S8qjJWiK6gLcEYy4u+CQ3TOe6fDaB9XfWCn6rrgW2mTrCBVSIg==",
          'x-gorgon': "8404006c1080d20e9c9bc1ad80e36363ff23e3cd0bc4fae2be58",
          'Cookie':f"sid_tt={session}"
        }
        response = requests.get(url, headers=headers, params=params)             
        try:
            for i in response.json()['followings']:
                    uid =(i['uid'])
                    threading.Thread(target=remove_fole,args=(uid,session)).start()
        except Exception as e:
            bot.send_message(message,"تم الأنتهاء من حذف جميع اليتابعهم الحساب ")  
            break      
def remove_fole(idf,session):
    device_brands = ["samsung", "huawei", "xiaomi", "apple", "oneplus"]
    device_types = ["SM-S928B", "P40", "Mi 11", "iPhone12,1", "OnePlus9"]
    regions = ["AE", "IQ", "US", "FR", "DE"]
    languages = ["en"]
    url = "https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/follow/"
    params = {
        "request_tag_from": "h5",
        "manifest_version_code": "350302",
        "_rticket": str(round(random.uniform(1.2, 1.6) * 100000000) * -1) + "4632",
        "app_language": random.choice(languages),
        "app_type": "normal",
        "iid": str(random.randint(1, 10**19)),
        "channel": "googleplay",
        "device_type": random.choice(device_types),
        "language": random.choice(languages),
        "host_abi": "arm64-v8a",
        "locale": random.choice(languages),
        "resolution": "1080*2290",
        "openudid": binascii.hexlify(urandom(8)).decode(),
        "update_version_code": "350302",
        "ac2": "wifi5g",
        "cdid": str(uuid.uuid4()),
        "sys_region": random.choice(regions),
        "os_api": str(random.randint(28, 34)),
        "timezone_name": "Asia/Baghdad",
        "dpi": str(random.choice([420, 480, 532])),
        "carrier_region": random.choice(regions),
        "ac": "wifi",
        "device_id": str(random.randint(1, 10**19)),
        "os_version": str(random.randint(10, 14)),
        "timezone_offset": str(random.randint(0, 14400)),
        "version_code": "350302",
        "app_name": "musically_go",
        "ab_version": "35.3.2",
        "version_name": "35.3.2",
        "device_brand": random.choice(device_brands),
        "op_region": random.choice(regions),
        "ssmix": "a",
        'app_version':'32.9.5', 
        "device_platform": "android",
        "build_number": "35.3.2",
        "region": random.choice(regions),
        "aid": "1340",
        "ts": str(round(random.uniform(1.2, 1.6) * 100000000) * -1),
        "okhttp_version": "4.1.103.57-ul",
        "use_store_region_cookie": "1"
    }
    
    
    params.update({
        "lite_flow_schedule": "new",
        "is_network_available": "true",
        "user_id": idf,
      #  "sec_user_id": "MS4wLjABAAAAB9WDGv_wNYh2Cvjr9LnbHvQ_WLjC2IShL0Kz2E5OTkVVJGhyqsGNap09kEIfVe9o",
        "type": "0",
        "from": "19",
        "from_page": "others_homepage",
        "os_version": "12",
        "version_code": "350302",
        "app_version": "35.3.2",
        "device_platform": "android",
        "aid": "1340",
        })
        
    signature = sign(
        params=(params)
    )
    headers = {
        "host": "api16-normal-c-alisg.tiktokv.com",
        "user-agent": "com.zhiliaoapp.musically.go/350302 (Linux; U; Android 12; ar_IQ; SO-51A; Build/58.2.B.0.520;tt-ok/3.12.13.21-ul)",
        "cookie": f"sessionid={session}",
        "x-ladon": "do3lABdOMze1UZ20/iTeoM2PIIioZlBLof6X+tBSnE34nq9A",
        "x-khronos": "1746618623",
        "x-argus": "6r4HpSr5bkBE8xdn7ow9XKB7MYYHb62VKRkg2mxvy4kR5U0XLeXQCLcBI2lPIVD1fkzqK0w8blOlIhfhVl1X2pwKRKId2XN+gK6L/tox+0CRxxYZthVWsYmGrRVVu5KMo3tA+cvoD/j7KamY5XqH9zAIoo3n8d2SLv08qbxBNovD93lKUyNMXpyk2S+sxch6zLWFGKrfn2XSe/+uyYtcF6EyUJkVfFRKSIxjRSpO/XUYgkBEJN0EKOXZpUC25sPkmQdSa3Mz2YVJDbILrYAJJ+7hAWSITZ7wVMGZh9YOu41+Ug==",
        "x-gorgon": "8404d04f1080578a8e1a0705361a78226d4f169cd520ad55ad0c"
    }
    headers.update({
                'x-ss-req-ticket': signature['x-ss-req-ticket'],
                'x-argus': signature["x-argus"],
                'x-gorgon': signature["x-gorgon"],
                'x-khronos': signature["x-khronos"],
                'x-ladon': signature["x-ladon"],
            })
    
    url = "https://api16-normal-c-alisg.tiktokv.com/lite/v2/relation/follow/"
    response = requests.post(url, headers=headers, params=params)        
def check(HSO,session):
    url = 'https://api16-normal-c-alisg.tiktokv.com/passport/account/info/v2/?scene=normal&multi_login=1&account_sdk_source=app&passport-sdk-version=19&os_api=25&device_type=A5010&ssmix=a&manifest_version_code=2018093009&dpi=191&carrier_region=JO&uoo=1&region=US&app_name=musical_ly&version_name=7.1.2&timezone_offset=28800&ts=1628767214&ab_version=7.1.2&residence=SA&cpu_support64=false&current_region=JO&ac2=wifi&ac=wifi&app_type=normal&host_abi=armeabi-v7a&channel=googleplay&update_version_code=2018093009&_rticket=1628767221573&device_platform=android&iid=7396386396296286392&build_number=7.1.2&locale=en&op_region=SA&version_code=200705&timezone_name=Asia%2FShanghai&cdid=f61ca549-c9ee-450b-90da-8854423b74e7&openudid=3e5afbd3f6dde322&sys_region=US&device_id=7296396296396396393&app_language=en&resolution=576*1024&device_brand=OnePlus&language=en&os_version=7.1.2&aid=1233&mcc_mnc=2947'
    headers={'Host': 'api16-normal-c-alisg.tiktokv.com', 'Cookie': 'sessionid='+session,'Accept-Encoding': 'gzip, deflate',
'User-Agent': 'com.zhiliaoapp.musically/2022107060 (Linux; U; Android 7.1.2; en_US; G011A; Build/N2G48H;tt-ok/3.10.0.2)'}
    ress = requests.get(url,headers=headers)

    if '"session expired, please sign in again"' in ress.text:
        bot.send_message(HSO,'السيزن أيدي خطأ')

        return
    else:
        bot.send_message(HSO,"جاري تحويل فيديوهات الحساب ألى خاصة أنتظر..")
        ids = ress.json()["data"]["user_id"]
        user=ress.json()['data']['username']
        get_vid(HSO,ids,session)
def nc(HSO):
    global tt
    bot.send_message(HSO,f"Done All Video: {tt}")
    tt=0
    return
def get_vid(HSO,idf,session):
   global tt
   while True:
        url = "https://api16-normal-c-alisg.tiktokv.com/lite/v2/public/item/list/"

        params = {
            'source': "0",
            'max_cursor': "0",
            'cursor': "0",
            'user_id': idf,
            'count': "100",
            'filter_private': "1",
            'cdn_cache_is_login': "1",
            'cdn_cache_strategy': "v0",
            'manifest_version_code': "360602",
            '_rticket': "1744457776181",
            'app_language': "en",
            'app_type': "normal",
            'iid': str(random.randint(1, 10**19)),
            'channel': "googleplay",
            'device_type': "RMX3511",
            'language': "en",
            'host_abi': "arm64-v8a",
            'locale': "en",
            'resolution': "1080*2236",
            'openudid': str(binascii.hexlify(os.urandom(8)).decode()),
            'update_version_code': "360602",
            'ac2': "wifi",
            'cdid': str(uuid.uuid4()),
            'sys_region': "US",
            'os_api': "33",
            'timezone_name': "Asia%2FBaghdad",
            'dpi': "360",
            'carrier_region': "US",
            'ac': "wifi",
            'device_id': str(random.randint(1, 10**19)),
            'os_version': "13",
            'timezone_offset': "10800",
            'version_code': "360602",
            'app_name': "musically_go",
            'ab_version': "36.6.2",
            'version_name': "36.6.2",
            'device_brand': "realme",
            'op_region': "US",
            'ssmix': "a",
            'device_platform': "android",
            'build_number': "36.6.2",
            'region': "US",
            'aid': "1340",
            'ts': str(round(random.uniform(1.2, 1.6) * 100000000) * -1)}
        headers = {
            'User-Agent': "com.zhiliaoapp.musically.go/360602 (Linux; U; Android 13; ar; RMX3511; Build/TP1A.220624.014;tt-ok/3.12.13.24-ul)",
            'passport-sdk-version': "30990",} 
        try:
            response = requests.get(url, params=params, headers=headers)
            if response.json()['status_msg']=='No more videos':
                nc(HSO)
                return
            
            ids = re.findall(r'"statistics":{"aweme_id"\s*:\s*"(\d+)"', response.text)
            if ids==[]:
                nc(HSO)
                return
            for ids in ids:
                threading.Thread(target=prv,args=(ids,session)).start()
        except:""
def destre(ids,session):
    url = "https://api16-normal-c-useast1a.tiktokv.com/aweme/v1/aweme/delete/?request_tag_from=h5&manifest_version_code=350302&_rticket=1746290729149&app_language=ar&app_type=normal&iid=7496924689664935687&channel=googleplay&device_type=RMX3941&language=ar&host_abi=arm64-v8a&locale=ar&resolution=1080*2290&openudid=4a4760153b7de268&update_version_code=350302&ac2=wifi5g&cdid=e1e7a0b5-26b0-4052-becb-723516452cbd&sys_region=IQ&os_api=34&timezone_name=Asia%2FBaghdad&dpi=480&carrier_region=IQ&ac=wifi&device_id=7458734982867355141&os_version=12&timezone_offset=10800&version_code=350302&app_name=musically_go&ab_version=35.3.2&version_name=35.3.2&device_brand=realme&op_region=IQ&ssmix=a&device_platform=android&build_number=35.3.2&region=IQ&aid=1340&ts=1746290524"

    payload = {
    'aweme_id': ids
    }

    headers = {
    'User-Agent': "com.zhiliaoapp.musically.go/350302 (Linux; U; Android 12; ar_IQ; RMX3941; Build/UKQ1.231108.001;tt-ok/3.12.13.21-ul)",
    'Accept-Encoding': "gzip",
    'rpc-persist-pyxis-policy-v-tnc': "1",
    'x-tt-req-timeout': "90000",
    'sdk-version': "2",
    'passport-sdk-version': "30990",
    'x-tt-ultra-lite': "1",
    'x-vc-bdturing-sdk-version': "2.3.2.i18n",
    'x-tt-store-region': "br",
    'x-tt-store-region-src': "uid",
    'Cookie': "sid_tt={}".format(session)
    }

    response = requests.post(url, data=payload, headers=headers)

    print(response.text)
def prv(ids,session):
    global tt
    url = f"https://api19-normal-c-alisg.tiktokv.com/aweme/v1/aweme/modify/visibility/?aweme_id={ids}&type=2&request_tag_from=h5&manifest_version_code=350302&_rticket=1746267938135&app_language=ar&app_type=normal&iid=7496924689664935687&channel=googleplay&device_type=RMX3941&language=ar&host_abi=arm64-v8a&locale=ar&resolution=1080*2290&openudid=4a4760153b7de268&update_version_code=350302&ac2=wifi5g&cdid=e1e7a0b5-26b0-4052-becb-723516452cbd&sys_region=IQ&os_api=34&timezone_name=Asia%2FBaghdad&dpi=480&carrier_region=IQ&ac=wifi&device_id=7458734982867355141&os_version=12&timezone_offset=10800&version_code=350302&app_name=musically_go&ab_version=35.3.2&version_name=35.3.2&device_brand=realme&op_region=IQ&ssmix=a&device_platform=android&build_number=35.3.2&region=IQ&aid=1340&ts=1746267893"
    headers = {
    'User-Agent': "com.zhiliaoapp.musically.go/350302 (Linux; U; Android 14; ar_IQ; RMX3941; Build/UKQ1.231108.001;tt-ok/3.12.13.21-ul)",
    'Accept-Encoding': "gzip",
    'rpc-persist-pyxis-policy-v-tnc': "1",
    'x-tt-req-timeout': "90000",
    'sdk-version': "2",
    'x-tt-ultra-lite': "1",
    'x-vc-bdturing-sdk-version': "2.3.2.i18n",
    'x-tt-store-region': "in",
    'x-tt-store-region-src': "uid",
    'Cookie': "sid_tt={}".format(session)
    }
    response = requests.get(url, headers=headers)
    if '"text":"خاص"'in response.text:
        tt+=1
        print(f"True : {tt}")
    if '"status_msg":"يجب أن تكون منشورات المحتوى المرتبط بعلامة تجارية مرئية للجميع أو للأصدقاء"'in response.text:
        destre(ids,session)
def hsn(chat_id):
    url = f"https://api.telegram.org/bot{token}/getChatMember?chat_id={ch}&user_id={chat_id}"
    response = requests.get(url)
    data = response.json()
    status = data.get('result', {}).get('status', '')
    return status

bot=telebot.TeleBot(token)
@bot.message_handler(commands=['admin'])
def admin_panel(message):
    if int(message.from_user.id)== int(ADMIN_ID): 
        pass
    else:
        return
    markup = telebot.types.InlineKeyboardMarkup(row_width=2)
    markup.add(
        telebot.types.InlineKeyboardButton("📊 إحصائيات", callback_data="stats"),
        telebot.types.InlineKeyboardButton("🚫 حظر عضو", callback_data="ban_user"),
        telebot.types.InlineKeyboardButton("✅ رفع الحظر", callback_data="unban_user"),
        telebot.types.InlineKeyboardButton("🧾 المحظورين", callback_data="list_banned"),
        telebot.types.InlineKeyboardButton("📢 إذاعة", callback_data="broadcast")
    )
    bot.send_message(message.chat.id, "🛠 لوحة تحكم الأدمن:", reply_markup=markup)
def hsn(chat_id):
    url = f"https://api.telegram.org/bot{token}/getChatMember?chat_id={ch}&user_id={chat_id}"
    response = requests.get(url)
    data = response.json()
    status = data.get('result', {}).get('status', '')
    return status
@bot.message_handler(commands=['start'])
def ss(message):
    save_user(message.chat.id)
    aa=message.chat.id
    if (aa) not in banned_users:
        pass
    else:
        bot.send_message(message.chat.id,"أنت محظور من أستخدام البوت")
        return
    status =hsn(message.chat.id)
    if status == 'member' or status == 'administrator' or status == 'creator':
       pass
    else:
        hso=ch.split("@")[1]
        print(hso)
        url="https://t.me/{}".format(hso)
        but=telebot.types.InlineKeyboardButton(text=f"{ch}",url=url)
        ad=telebot.types.InlineKeyboardMarkup(row_width=2)
        ad.add(but)
        bot.send_message(message.chat.id,text="عليك الأشتراك بقناة البوت أولا 🧚‍♀️",reply_markup=ad)
        return
    str4=telebot.types.InlineKeyboardMarkup(row_width=2)
    str4.add(
        telebot.types.InlineKeyboardButton("حذف اليتابعهم الحساب ",callback_data="ST5"),
        telebot.types.InlineKeyboardButton("أخفاء جميع المقاطع",callback_data="ST6"),
        telebot.types.InlineKeyboardButton("سحب سيشن ايدي ",url="https://vt.tiktok.com/ZSkUaFXQf/")
    )
    bot.send_message(message.chat.id,"مرحبا بك في بوت ASTRH لخدمات التيكتوك",reply_markup=str4,parse_mode='Markdown')
@bot.callback_query_handler(func=lambda call:True)
def clss(call):
    if call.data=="ST6":
        nm = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text="ارسل سيزن حسابك ")
        bot.register_next_step_handler(nm,prvt) 
    elif call.data=="ST5":
        nms = bot.edit_message_text(chat_id=call.message.chat.id,message_id=call.message.message_id,text="ارسل سيزن حسابك ")
        bot.register_next_step_handler(nms,folg)
        acd=call.from_user.id
    if int(call.from_user.id) == int(ADMIN_ID):
        pass
    else:
        return
    if call.data == "stats":
        tss = "\n".join([str(u) for u in banned_users])
        fil= len(open("users.txt",'r').read().splitlines())
        bot.send_message(call.message.chat.id, f"👥 عدد المستخدمين: {fil}\n🚫 المحظورين: {len(tss.splitlines())}")
    elif call.data == "ban_user":
        bot.send_message(call.message.chat.id, "🔢 أرسل معرف المستخدم لحظره:")
        bot.register_next_step_handler(call.message, ban_step)
    elif call.data == "unban_user":
        bot.send_message(call.message.chat.id, "🔢 أرسل معرف المستخدم لرفع الحظر:")
        bot.register_next_step_handler(call.message, unban_step)
    elif call.data == "list_banned":
        if not banned_users:
            bot.send_message(call.message.chat.id, "✅ لا يوجد مستخدمين محظورين.")
        else:
            text = "\n".join([str(u) for u in banned_users])
            bot.send_message(call.message.chat.id, f"🚫 المحظورين:\n{text}")
    elif call.data == "broadcast":
        bot.send_message(call.message.chat.id, "📨 أرسل الرسالة التي تريد إذاعتها:")
        bot.register_next_step_handler(call.message, broadcast_step)
def folg(message):
    Sese=str(message.text)
    if not re.fullmatch(r"[a-zA-Z0-9_/]+", Sese):
            bot.reply_to(message, "⚠️ Dont send arbic ")
            return
    threading.Thread(target=checkT,args=(message.chat.id,Sese)).start()
def prvt(message):
    Sese=str(message.text)
    if not re.fullmatch(r"[a-zA-Z0-9_/]+", Sese):
            bot.reply_to(message, "⚠️ Dont send arbic ")
            return
    threading.Thread(target=check,args=(message.chat.id,Sese)).start()

#user_list = set() 
def ban_step(message):
    global banned_users
    if not message.text.isdigit():
        bot.send_message(message.chat.id, "❌ الرجاء إدخال ID رقمي فقط.")
        return
    user_id = int(message.text)
    banned_users.append(user_id)
    bot.send_message(message.chat.id, f"🚫 تم حظر المستخدم صاحب ID: {user_id}")
def unban_step(message):
    if not message.text.isdigit():
        bot.send_message(message.chat.id, "❌ الرجاء إدخال ID رقمي فقط.")
        return
    user_id = int(message.text)
    if user_id in banned_users:
        banned_users.remove(user_id)
        bot.send_message(message.chat.id, f"✅ تم رفع الحظر عن المستخدم صاحب ID: {user_id}")
    else:
        bot.send_message(message.chat.id, "⚠️ هذا المستخدم غير محظور.")
def broadcast_step(message):
    text = message.text
    count = 0
    try:
        with open("users.txt", "r") as file:
            users = file.read().splitlines()
        for user in users:
            try:
                bot.send_message(int(user), text)
                count += 1
            except:
                continue
    except FileNotFoundError:
        bot.send_message(message.chat.id, " لا يوجد مستخدمين  .")
        return
    bot.send_message(message.chat.id, f"📣 تم إرسال الرسالة إلى {count} مستخدم.")
bot.infinity_polling()