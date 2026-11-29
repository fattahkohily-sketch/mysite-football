
from flask import Flask, render_template_string, request, redirect, session
import json, datetime, os
app = Flask(__name__)
app.secret_key = "wahl-secure-2026"
DATA_FILE="articles.json"
USERS_FILE="users.json"

def load_json(f, default):
    try:
        if os.path.exists(f):
            with open(f,'r',encoding='utf-8') as file:
                return json.load(file)
    except: pass
    return default

def save_json(f,data):
    with open(f,'w',encoding='utf-8') as file:
        json.dump(data,file,ensure_ascii=False,indent=2)

def load_articles():
    arts=load_json(DATA_FILE,[])
    # تنظيف خبر صوت الحقيقة
    arts=[a for a in arts if "صوت الحقيقة" not in a.get("title","") and "صوت الحقيقة" not in a.get("summary","")]
    return arts

def load_users():
    return load_json(USERS_FILE,[])

STYLE='''
<style>
*{margin:0;padding:0;box-sizing:border-box}body{background:#0a0c10;color:#e5e7eb;font-family:system-ui;direction:rtl;padding-bottom:75px}
.header{background:#151821;border-bottom:1px solid #1f2937;padding:12px 16px;display:flex;justify-content:space-between;align-items:center;position:sticky;top:0;z-index:100}
.logo{font-weight:900;font-size:17px;color:#fff}.logo span{color:#ef4444}
.card{background:#1a1d27;border:1px solid #222631;border-radius:14px;padding:14px;margin:10px 12px}
.cat{font-size:11px;padding:3px 8px;border-radius:10px;font-weight:700}
.cat-عاجل{background:#ef4444;color:#fff}.cat-محلية{background:#2563eb;color:#fff}.cat-دولية{background:#7c3aed;color:#fff}.cat-رأي{background:#334155;color:#cbd5e1}
.bottom-nav{position:fixed;bottom:0;left:0;right:0;background:#151821;border-top:1px solid #222631;display:flex;justify-content:space-around;padding:8px 0 12px;z-index:200}
.bottom-nav a{color:#9ca3af;text-decoration:none;font-size:11px;text-align:center;flex:1;padding:6px}
.bottom-nav a.active{color:#fff;font-weight:800}
.ic{width:28px;height:28px;background:#1e222e;border-radius:50%;display:flex;align-items:center;justify-content:center;margin:0 auto 4px}
.login-box{max-width:380px;margin:40px auto;background:#1a1d27;border:1px solid #222631;border-radius:16px;padding:20px}
.input{width:100%;padding:12px;margin:6px 0;border-radius:10px;border:1px solid #333;background:#0f1115;color:#fff}
.btn{width:100%;padding:12px;border:none;border-radius:10px;font-weight:800;cursor:pointer;margin-top:8px}
.btn-red{background:#ef4444;color:#fff}.btn-white{background:#fff;color:#000}.btn-dark{background:#1e222e;color:#fff;border:1px solid #333}
</style>
'''

# الصفحة الرئيسية - بوابة الدخول
@app.route("/")
def home():
    # اذا مش مسجل دخول - ودية لصفحة الدخول
    if not session.get("publisher") and not session.get("reader"):
        return redirect("/auth")
    arts=load_articles()
    cat=request.args.get("cat","الكل")
    if cat!="الكل":
        arts=[a for a in arts if cat in a.get("category","")]
    arts=sorted(arts,key=lambda x:x.get("id",0),reverse=True)
    is_pub=session.get("publisher")
    user_email=session.get("reader_email","")
    html=STYLE+'''
    <div class="header"><div class="logo">🐐 وعل <span>NEWS</span></div><div style="font-size:11px;color:#6b7280">{% if is_pub %}الناشر: فتاح{% else %}{{user_email}}{% endif %} | <a href="/logout" style="color:#ef4444;text-decoration:none">خروج</a></div></div>
    {% if is_pub %}<div style="padding:10px 12px"><a href="/publisher/new?key=kohily2026" style="background:#ef4444;color:#fff;padding:8px 14px;text-decoration:none;border-radius:20px;font-size:12px">+ نشر خبر جديد</a> <a href="/publisher/dashboard?key=kohily2026" style="color:#9ca3af;font-size:12px">لوحة التحكم</a></div>{% endif %}
    <div style="padding:10px 12px;color:#6b7280;font-size:12px">🐐 وعل نيوز - {% if is_pub %}وضع الناشر{% else %}مرحبا {{user_email}}{% endif %}</div>
    {% if not arts %}<div style="text-align:center;padding:60px 20px;color:#6b7280"><div style="font-size:40px">🐐</div><p>لا يوجد اخبار في {{cat}} حاليا</p>{% if is_pub %}<p style="font-size:12px;margin-top:8px">اضغط + لنشر اول خبر</p>{% endif %}</div>{% endif %}
    {% for a in arts %}
    <div class="card">
        <div style="display:flex;justify-content:space-between"><span style="font-size:11px;color:#6b7280">{{a.get("date","")}} | {{a.get("views",0)}} مشاهدة</span><span class="cat cat-{{a.get("category","")}}">{{a.get("category","")}}</span></div>
        <a href="/article/{{a.get("id")}}" style="text-decoration:none;color:#fff"><h2 style="font-size:17px;margin:8px 0;line-height:1.4">{{a.get("title","")}}</h2></a>
        <p style="color:#9ca3af;font-size:13px">{{a.get("summary","")}}</p>
        <div style="font-size:11px;color:#6b7280;margin-top:6px">بقلم: {{a.get("author","وعل نيوز")}}</div>
    </div>
    {% endfor %}
    <div class="bottom-nav">
        <a href="/?cat=عاجل" class="{{'active' if cat=='عاجل' else ''}}"><div class="ic">🔴</div>عاجل</a>
        <a href="/?cat=محلية" class="{{'active' if cat=='محلية' else ''}}"><div class="ic">📍</div>محلية</a>
        <a href="/?cat=دولية" class="{{'active' if cat=='دولية' else ''}}"><div class="ic">🌍</div>دولية</a>
        <a href="/?cat=رأي" class="{{'active' if cat=='رأي' else ''}}"><div class="ic">💬</div>رأي</a>
    </div>
    '''
    return render_template_string(html, arts=arts, cat=cat, is_pub=is_pub, user_email=user_email)

@app.route("/article/<int:id>")
def article_page(id):
    if not session.get("publisher") and not session.get("reader"):
        return redirect("/auth")
    arts=load_articles()
    art=next((a for a in arts if a.get("id")==id),None)
    if not art: return "غير موجود",404
    # زيادة مشاهدة
    try:
        all_data=load_json(DATA_FILE,[])
        for x in all_data:
            if x.get("id")==id: x["views"]=x.get("views",0)+1
        save_json(DATA_FILE,all_data)
    except: pass
    html=STYLE+f'''
    <div class="header"><a href="/" style="text-decoration:none"><div class="logo">🐐 وعل <span>NEWS</span></div></a><a href="/logout" style="color:#ef4444;font-size:12px;text-decoration:none">خروج</a></div>
    <div style="max-width:700px;margin:10px auto;padding:16px">
        <span class="cat cat-{art.get("category","")}">{art.get("category","")}</span>
        <h1 style="margin:12px 0;font-size:22px;color:#fff;line-height:1.3">{art.get("title","")}</h1>
        <div style="background:#1e222e;padding:12px;border-radius:10px;border-right:3px solid #ef4444;margin:12px 0">{art.get("summary","")}</div>
        <div style="line-height:2;color:#d1d5db;white-space:pre-wrap">{art.get("content","")}</div>
        { "<div style='margin-top:20px;padding:10px;background:#fef3c7;color:#000;border-radius:8px;font-size:12px'>🔔 سيتم ارسال اشعار عاجل الى كل المشتركين عبر البريد: "+art.get("category","")+"</div>" if art.get("category")=="عاجل" else "" }
    </div>
    <div class="bottom-nav"><a href="/?cat=عاجل"><div class="ic">🔴</div>عاجل</a><a href="/?cat=محلية"><div class="ic">📍</div>محلية</a><a href="/?cat=دولية"><div class="ic">🌍</div>دولية</a><a href="/?cat=رأي"><div class="ic">💬</div>رأي</a></div>
    '''
    return html

@app.route("/auth", methods=["GET","POST"])
def auth():
    if session.get("publisher") or session.get("reader"):
        return redirect("/")
    msg=""
    if request.method=="POST":
        typ=request.form.get("type")
        if typ=="publisher":
            user=request.form.get("user","").strip()
            pwd=request.form.get("pwd","").strip()
            if user=="admin" and pwd=="kohily2026":
                session["publisher"]=True
                session["reader"]=False
                return redirect("/?cat=الكل")
            else:
                msg="❌ اسم الناشر او كلمة السر خطأ"
        else:
            email=request.form.get("email","").strip()
            pwd=request.form.get("pwd","").strip()
            action=request.form.get("action")
            users=load_users()
            if action=="register":
                if any(u.get("email")==email for u in users):
                    msg="❌ الايميل مسجل من قبل - سجل دخول"
                elif "@" not in email:
                    msg="❌ اكتب ايميل صحيح"
                else:
                    users.append({"email":email,"password":pwd,"date":datetime.datetime.now().strftime("%Y-%m-%d")})
                    save_json(USERS_FILE,users)
                    session["reader"]=True
                    session["reader_email"]=email
                    session["publisher"]=False
                    return redirect("/")
            else:
                found=next((u for u in users if u.get("email")==email and u.get("password")==pwd),None)
                if found:
                    session["reader"]=True
                    session["reader_email"]=email
                    session["publisher"]=False
                    return redirect("/")
                else:
                    msg="❌ الايميل او كلمة السر خطأ - سجل اول مرة"

    html=STYLE+f'''
    <div style="text-align:center;padding:20px 0 10px"><div style="font-size:48px">🐐</div><h1 style="font-size:22px">وعل NEWS</h1><p style="color:#6b7280;font-size:12px">WAHL NEWS - منصة سياسية</p></div>
    <div class="login-box">
        <div style="display:flex;gap:6px;margin-bottom:16px"><button onclick="showPub()" id="btnPub" class="btn btn-white" style="flex:1">👑 الناشر</button><button onclick="showReader()" id="btnReader" class="btn btn-dark" style="flex:1">👥 القراء</button></div>
        <div style="color:#ef4444;font-size:12px;text-align:center;margin-bottom:8px">{msg}</div>

        <form method="post" id="formPub">
            <input type="hidden" name="type" value="publisher">
            <p style="font-size:12px;color:#9ca3af;margin-bottom:8px">دخول خاص بالناشر فقط (مخفي عن العلن)</p>
            <input name="user" class="input" placeholder="اسم المستخدم - admin" value="admin" required>
            <input name="pwd" type="password" class="input" placeholder="كلمة السر" value="kohily2026" required>
            <button class="btn btn-red">دخول الناشر 🐐</button>
            <p style="font-size:10px;color:#6b7280;margin-top:10px;text-align:center">رابط مخفي: /publisher/dashboard?key=kohily2026</p>
        </form>

        <form method="post" id="formReader" style="display:none">
            <input type="hidden" name="type" value="reader">
            <p style="font-size:12px;color:#9ca3af;margin-bottom:8px">دخول القراء - بالإيميل ليصلك اشعار العاجل</p>
            <input name="email" type="email" class="input" placeholder="البريد الإلكتروني - example@gmail.com" required>
            <input name="pwd" type="password" class="input" placeholder="كلمة سر خاصة بك" required>
            <div style="display:flex;gap:6px"><button name="action" value="login" class="btn btn-white" style="flex:1">دخول</button><button name="action" value="register" class="btn btn-dark" style="flex:1">تسجيل جديد</button></div>
            <p style="font-size:10px;color:#6b7280;margin-top:10px;text-align:center">🔔 عند نشر خبر عاجل سيصلك تنبيه على ايميلك</p>
        </form>
    </div>
    <script>
    function showPub(){{document.getElementById('formPub').style.display='block';document.getElementById('formReader').style.display='none';document.getElementById('btnPub').className='btn btn-white';document.getElementById('btnReader').className='btn btn-dark'}}
    function showReader(){{document.getElementById('formReader').style.display='block';document.getElementById('formPub').style.display='none';document.getElementById('btnReader').className='btn btn-white';document.getElementById('btnPub').className='btn btn-dark'}}
    </script>
    '''
    return html

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/auth")

# لوحة الناشر المخفية
@app.route("/publisher/dashboard")
def pub_dash():
    if not session.get("publisher") and request.args.get("key")!="kohily2026":
        return redirect("/auth")
    session["publisher"]=True
    arts=load_articles()
    users=load_users()
    rows="".join([f"<tr><td>{a.get('id')}</td><td>{a.get('title')[:40]}</td><td>{a.get('category')}</td><td>{a.get('views',0)}</td><td><a href='/publisher/delete/{a.get('id')}?key=kohily2026' style='color:#ef4444'>حذف</a></td></tr>" for a in arts])
    emails="".join([f"<li>{u.get('email')} - {u.get('date')}</li>" for u in users[-10:]])
    return f"<html dir=rtl><meta charset=UTF-8><body style='background:#0f1115;color:#fff;font-family:system-ui;padding:12px'><h2>🐐 لوحة وعل نيوز - الناشر</h2><p>المشتركين بالايميل للعاجل: {len(users)}</p><ul style='font-size:11px;color:#9ca3af'>{emails}</ul><a href='/publisher/new?key=kohily2026' style='background:#ef4444;color:#fff;padding:8px 14px;text-decoration:none;border-radius:8px'>+ خبر جديد</a> <a href='/' style='color:#fff;margin-right:10px'>عرض الموقع</a><table border=1 style='width:100%;margin-top:12px;border-collapse:collapse;background:#1a1d27'><tr><th>ID</th><th>عنوان</th><th>قسم</th><th>مشاهدة</th><th>حذف</th></tr>{rows}</table></body></html>"

@app.route("/publisher/new", methods=["GET","POST"])
def pub_new():
    if not session.get("publisher") and request.args.get("key")!="kohily2026":
        return redirect("/auth")
    if request.method=="POST":
        all_data=load_json(DATA_FILE,[])
        nid=max([a.get("id",0) for a in all_data],default=0)+1
        cat=request.form.get("category")
        all_data.append({"id":nid,"title":request.form.get("title"),"category":cat,"summary":request.form.get("summary"),"content":request.form.get("content"),"author":request.form.get("author","وعل نيوز"),"date":datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),"views":0})
        save_json(DATA_FILE,all_data)
        # لو عاجل - هنا مكان ارسال الايميلات (محاكاة)
        if cat=="عاجل":
            print(f"ارسال تنبيه عاجل الى {len(load_users())} مشترك")
        return redirect("/")
    return "<html dir=rtl><meta charset=UTF-8><body style='background:#0f1115;color:#fff;padding:16px;max-width:600px;margin:auto'><h2>🐐 نشر خبر جديد - وعل نيوز</h2><form method=post style='background:#1a1d27;padding:16px;border-radius:12px'><input name=title placeholder='عنوان الخبر' required style='width:100%;padding:10px;margin:6px 0;border-radius:8px;background:#0f1115;color:#fff;border:1px solid #333'><select name=category style='width:100%;padding:10px;margin:6px 0;border-radius:8px;background:#0f1115;color:#fff'><option>عاجل</option><option>محلية</option><option>دولية</option><option>رأي</option></select><input name=summary placeholder='ملخص الخبر' style='width:100%;padding:10px;margin:6px 0;border-radius:8px;background:#0f1115;color:#fff;border:1px solid #333'><textarea name=content rows=10 placeholder='نص الخبر كامل' required style='width:100%;padding:10px;margin:6px 0;border-radius:8px;background:#0f1115;color:#fff;border:1px solid #333'></textarea><input name=author value='وعل نيوز' style='width:100%;padding:10px;margin:6px 0;border-radius:8px;background:#0f1115;color:#fff;border:1px solid #333'><button style='width:100%;padding:12px;background:#ef4444;color:#fff;border:none;border-radius:8px;font-weight:800'>نشر {% if False %}و ارسال تنبيه عاجل{% endif %}</button></form><p style='font-size:11px;color:#6b7280;margin-top:10px'>اذا اخترت تصنيف عاجل سيتم حفظه لارسال اشعار لكل الايميلات المسجلة</p></body></html>"

@app.route("/publisher/delete/<int:id>")
def pub_del(id):
    if not session.get("publisher") and request.args.get("key")!="kohily2026":
        return redirect("/auth")
    all_data=load_json(DATA_FILE,[])
    all_data=[a for a in all_data if a.get("id")!=id]
    save_json(DATA_FILE,all_data)
    return redirect("/publisher/dashboard?key=kohily2026")

if __name__=="__main__":
    app.run(host="0.0.0.0",port=5000)
