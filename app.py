
from flask import Flask, render_template_string, request, redirect, session, jsonify
import json, datetime
app = Flask(__name__)
app.secret_key = "wahl-news-2026-ibex"
DATA_FILE = "articles.json"
USERS_FILE = "users.json"
def load_json(f, default):
    try:
        import json
        with open(f, "r", encoding="utf-8") as file:
            return json.load(file)
    except:
        return default
def save_json(f, data):
    import json
    with open(f, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=2)
def load_articles():
    return load_json(DATA_FILE, [
        {"id":1,"title":"انطلاق 🐐 وعل نيوز - صوت الحقيقة من عدن","category":"عاجل","summary":"وعل نيوز منصة سياسية حرة تنقل الخبر بمهنية ومصداقية.","content":"نعلن اليوم انطلاق وعل نيوز WAHL NEWS منصة سياسية مستقلة من عدن.","author":"وعل نيوز","tags":"وعل نيوز,عدن","date":"2026-05-13 22:00","views":89,"likes":12,"comments":[]},
        {"id":2,"title":"قراءة في المشهد السياسي اليمني: الى اين؟","category":"سياسة محلية","summary":"تحليل معمق لتطورات المشهد السياسي في اليمن وتأثيراته المحلية والاقليمية.","content":"تحليل معمق لتطورات المشهد السياسي...","author":"فتاح","tags":"اليمن","date":"2026-05-13","views":125,"likes":8,"comments":[]}
    ])
def load_users():
    return load_json(USERS_FILE, [])
BASE = '''
<style>
*{margin:0;padding:0;box-sizing:border-box}body{background:#0f1115;color:#e5e7eb;font-family:system-ui;direction:rtl;line-height:1.6}
.header{background:#151821;border-bottom:1px solid #222;padding:12px 16px;position:sticky;top:0;z-index:100;display:flex;justify-content:space-between;align-items:center}
.logo{font-weight:900;font-size:18px;color:#fff}.logo span{color:#ef4444}
.nav{display:flex;gap:6px;padding:10px 12px;overflow-x:auto;background:#0f1115;border-bottom:1px solid #1f2937}
.nav a{padding:6px 12px;background:#1e222e;border-radius:20px;color:#9ca3af;text-decoration:none;font-size:13px}
.nav a.active{background:#fff;color:#000;font-weight:700}
.breaking{background:#b91c1c;color:#fff;padding:8px 12px;font-size:13px}
.article-card{background:#1a1d27;border:1px solid #222631;border-radius:14px;padding:14px;margin:10px 12px}
.cat{font-size:11px;padding:3px 8px;border-radius:10px;font-weight:700;background:#ef4444;color:#fff}
</style>
'''
@app.route("/")
def home():
    arts = sorted(load_articles(), key=lambda x: x["id"], reverse=True)
    html = BASE + '''
    <div class="header"><div class="logo">🐐 منصة سياسية - <span>وعل NEWS</span></div><div style="font-size:10px;color:#6b7280">WAHL</div></div>
    <div class="nav"><a href="/" class="active">الكل</a><a href="/?cat=عاجل">عاجل</a><a href="/?cat=محلية">محلية</a><a href="/?cat=دولية">دولية</a><a href="/?cat=تقارير">تقارير</a><a href="/?cat=رأي">رأي</a></div>
    <div class="breaking">🚨 عاجل - انطلاق منصة وعل نيوز 🐐 السياسية - منصة للرأي الحر</div>
    {% for a in arts %}
    <div class="article-card">
        <div style="display:flex;justify-content:space-between"><span style="font-size:11px;color:#6b7280">{{a.date}} | {{a.views}} مشاهدة</span><span class="cat">{{a.category}}</span></div>
        <a href="/article/{{a.id}}" style="text-decoration:none;color:#fff"><h2 style="font-size:17px;margin:8px 0">{{a.title}}</h2></a>
        <p style="color:#9ca3af;font-size:13px">{{a.summary}}</p>
    </div>
    {% endfor %}
    <div style="padding:20px;text-align:center"><a href="/publisher/login" style="color:#4ade80">دخول الناشر 🐐 وعل نيوز</a> | <a href="/reader/login" style="color:#60a5fa">دخول القراء</a></div>
    '''
    return render_template_string(html, arts=arts)
@app.route("/article/<int:id>")
def article_page(id):
    arts = load_articles()
    art = next((a for a in arts if a["id"]==id), None)
    if not art: return "غير موجود",404
    art["views"]+=1
    save_json(DATA_FILE, arts)
    html = BASE + '''
    <div class="header"><a href="/" style="text-decoration:none"><div class="logo">🐐 وعل <span>NEWS</span></div></a></div>
    <div style="max-width:700px;margin:10px auto;padding:16px">
        <span class="cat">{{art.category}}</span>
        <h1 style="margin:12px 0;font-size:22px;color:#fff">{{art.title}}</h1>
        <div style="background:#1e222e;padding:12px;border-radius:10px;border-right:3px solid #ef4444;margin:12px 0">{{art.summary}}</div>
        <div style="line-height:2;color:#d1d5db;white-space:pre-wrap">{{art.content}}</div>
    </div>
    '''
    return render_template_string(html, art=art)
@app.route("/publisher/login", methods=["GET","POST"])
def publisher_login():
    if request.method=="POST":
        if request.form.get("user")=="admin" and request.form.get("pass")=="kohily2026":
            session["publisher"]=True
            return redirect("/publisher/dashboard?key=kohily2026")
    return "<html dir=rtl><meta charset=UTF-8><body style='background:#0f1115;color:#fff;padding:20px'><div style='max-width:360px;margin:80px auto;text-align:center'><h2>🐐 دخول ناشر وعل نيوز</h2><form method=post><input name=user value=admin style='width:100%;padding:10px'><input name=pass type=password value=kohily2026 style='width:100%;padding:10px'><button style='width:100%;padding:10px;background:#ef4444;color:#fff'>دخول</button></form></div></body></html>"
@app.route("/publisher/dashboard")
def publisher_dash():
    if not session.get("publisher") and request.args.get("key")!="kohily2026":
        return redirect("/publisher/login")
    return "<h2>🐐 لوحة وعل نيوز</h2><a href='/'>عرض الموقع</a>"
@app.route("/reader/login")
def reader_login():
    return "reader"
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
