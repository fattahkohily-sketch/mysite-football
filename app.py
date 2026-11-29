from flask import Flask, render_template_string, request, redirect, url_for, session
import os, json, datetime, re
from functools import wraps

app = Flask(__name__)
app.secret_key = "kohily-politics-2026-secret"

DATA_FILE = "articles.json"

# تحميل المقالات
def load_articles():
    if not os.path.exists(DATA_FILE):
        return [
            {"id":1,"title":"انطلاق منصة KOHILY السياسية - منصة للرأي الحر","category":"عاجل","summary":"منصة جديدة تفتح المجال للتحليل السياسي الموثوق والسريع من عدن إلى العالم.","content":"بسم الله نبدأ... هذه أول مقالة في المنصة الجديدة. هنا ستجد التحليلات السياسية، الأخبار العاجلة، ومقالات الرأي بكل مصداقية وشفافية. نعدكم بالسرعة والدقة والفصل بين الخبر والرأي.","author":"فتاح كهلي","tags":"اليمن,عدن,سياسة","image":"","date":"2026-05-13","views":125},
            {"id":2,"title":"قراءة في المشهد السياسي اليمني: إلى أين؟","category":"سياسة محلية","summary":"تحليل معمق لتطورات المشهد السياسي في اليمن وتأثيراته المحلية والإقليمية.","content":"المشهد اليمني يشهد تحولات متسارعة... (اكتب تحليلك هنا)","author":"فتاح كهلي","tags":"اليمن,تحليل","image":"","date":"2026-05-13","views":89}
        ]
    with open(DATA_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_articles(articles):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(articles, f, ensure_ascii=False, indent=2)

def login_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        if not session.get("logged"): return redirect("/admin/login")
        return f(*args, **kwargs)
    return decorated

# الصفحة الرئيسية
@app.route("/")
def home():
    articles = load_articles()
    category = request.args.get("cat")
    if category:
        articles = [a for a in articles if a["category"]==category]
    articles = sorted(articles, key=lambda x: x["id"], reverse=True)
    
    html = """
    <!DOCTYPE html><html dir="rtl" lang="ar"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>KOHILY | منصة سياسية متكاملة</title>
    <script data-cfasync="false" src="https://czernik.org/14/5b080eced308fc0c2ca0fc371da0f38f"></script>
    <style>
    *{margin:0;padding:0;box-sizing:border-box}body{background:#0a0e14;color:#e6edf3;font-family:system-ui;line-height:1.7}
    .header{background:#111a26;border-bottom:2px solid #c41e1e;padding:16px 20px;position:sticky;top:0;z-index:10}
    .logo{font-weight:900;font-size:24px;color:#fff}.logo span{color:#ff3b3b}
    .nav{display:flex;gap:8px;overflow-x:auto;padding:12px 20px;background:#0f1823;border-bottom:1px solid #1e2d3d}
    .nav a{padding:6px 14px;background:#1a2a3a;border-radius:20px;color:#9fb0c0;text-decoration:none;font-size:13px;white-space:nowrap}
    .nav a.active{background:#c41e1e;color:#fff}
    .breaking{background:#c41e1e;color:#fff;padding:8px 20px;font-size:13px;display:flex;gap:10px;align-items:center}
    .container{max-width:900px;margin:0 auto;padding:20px}
    .article{background:#111a26;border:1px solid #1e2d3d;border-radius:12px;padding:18px;margin-bottom:14px;transition:.2s}
    .article:hover{border-color:#c41e1e}
    .cat{font-size:11px;background:#c41e1e;color:#fff;padding:3px 8px;border-radius:10px}
    .ad{margin:16px 0;background:#0d151e;border:1px dashed #2a3d4a;border-radius:10px;padding:10px;text-align:center}
    </style></head><body>
    <div class="header"><div class="logo">KOHILY <span>NEWS</span> - منصة سياسية</div></div>
    <div class="nav">
    <a href="/" class="{{'active' if not cat else ''}}">الكل</a>
    <a href="/?cat=عاجل" class="{{'active' if cat=='عاجل' else ''}}">🔴 عاجل</a>
    <a href="/?cat=سياسة محلية">محلية</a>
    <a href="/?cat=سياسة دولية">دولية</a>
    <a href="/?cat=ملفات وتقارير">تقارير</a>
    <a href="/?cat=مقالات رأي">رأي</a>
    <a href="/admin" style="margin-right:auto;background:#2a3a4a">✍️ نشر</a>
    </div>
    {% if breaking %}
    <div class="breaking"><span>عاجل</span> {{breaking[0].title}}</div>
    {% endif %}
    <div class="container">
    <div class="ad"><script>atOptions={'key':'8a4fa8b13b734e19627a82745d7dd1ab','format':'iframe','height':60,'width':468,'params':{}}</script><script src="https://czernik.org/22/8a4fa8b13b734e19627a82745d7dd1ab"></script></div>
    {% for a in articles %}
    <div class="article">
    <div style="display:flex;justify-content:space-between;margin-bottom:8px"><span class="cat">{{a.category}}</span><span style="font-size:11px;color:#6a7a8a">{{a.date}} | {{a.views}} مشاهدة</span></div>
    <a href="/article/{{a.id}}" style="text-decoration:none;color:#fff"><h2 style="font-size:19px;margin-bottom:6px">{{a.title}}</h2></a>
    <p style="color:#9fb0c0;font-size:14px">{{a.summary}}</p>
    <div style="margin-top:10px;font-size:12px;color:#6a7a8a">بقلم: {{a.author}} | #{{a.tags}}</div>
    </div>
    {% endfor %}
    <div class="ad"><script>atOptions={'key':'8a4fa8b13b734e19627a82745d7dd1ab','format':'iframe','height':60,'width':468,'params':{}}</script><script src="https://czernik.org/22/8a4fa8b13b734e19627a82745d7dd1ab"></script></div>
    </div></body></html>
    """
    breaking = [a for a in load_articles() if a["category"]=="عاجل"]
    return render_template_string(html, articles=articles, breaking=breaking, cat=category)

@app.route("/article/<int:id>")
def article_page(id):
    articles = load_articles()
    art = next((a for a in articles if a["id"]==id), None)
    if not art: return "غير موجود",404
    art["views"]+=1
    save_articles(articles)
    html = f"""
    <!DOCTYPE html><html dir="rtl" lang="ar"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1">
    <title>{art['title']}</title>
    <style>body{{background:#0a0e14;color:#e6edf3;font-family:system-ui;padding:20px;max-width:800px;margin:auto;line-height:1.9}}
    .back{{color:#ff3b3b;text-decoration:none}}h1{{margin:16px 0}}p{{color:#cbd5e0}}</style></head><body>
    <a href="/" class="back">← رجوع</a>
    <div style="margin-top:12px"><span style="background:#c41e1e;padding:3px 8px;border-radius:10px;font-size:12px">{art['category']}</span> <span style="font-size:12px;color:#6a7a8a">{art['date']}</span></div>
    <h1>{art['title']}</h1>
    <div style="color:#9fb0c0;margin-bottom:16px">بقلم: {art['author']} | {art['tags']}</div>
    <p>{art['content'].replace(chr(10), '<br>')}</p>
    </body></html>
    """
    return html

@app.route("/admin/login", methods=["GET","POST"])
def login():
    if request.method=="POST":
        if request.form.get("user")=="admin" and request.form.get("pass")=="kohily2026":
            session["logged"]=True
            return redirect("/admin")
        return "خطأ في الدخول"
    return '<form method="post" style="max-width:300px;margin:100px auto;text-align:center"><h3>دخول الناشر</h3><input name="user" placeholder="admin" style="width:100%;padding:10px;margin:8px 0"><input name="pass" type="password" placeholder="kohily2026" style="width:100%;padding:10px"><button style="width:100%;padding:10px;background:#c41e1e;color:#fff;border:none;margin-top:8px">دخول</button></form>'

@app.route("/admin")
@login_required
def admin():
    articles = load_articles()
    rows = "".join([f"<tr><td>{a['id']}</td><td>{a['title'][:40]}</td><td>{a['category']}</td><td><a href='/admin/edit/{a['id']}'>تعديل</a> | <a href='/admin/delete/{a['id']}' onclick='return confirm(\"حذف؟\")'>حذف</a></td></tr>" for a in reversed(articles)])
    return f"""
    <html dir="rtl"><head><meta charset="UTF-8"><style>body{{font-family:system-ui;padding:20px}}table{{width:100%;border-collapse:collapse}}td,th{{border:1px solid #ccc;padding:8px}}a{{color:#c41e1e}}</style></head><body>
    <h2>لوحة تحكم KOHILY</h2><a href="/admin/new" style="background:#c41e1e;color:#fff;padding:8px 14px;text-decoration:none;border-radius:6px">+ مقال جديد</a> <a href="/admin/logout" style="float:left">خروج</a>
    <table style="margin-top:16px"><tr><th>ID</th><th>العنوان</th><th>القسم</th><th>إجراء</th></tr>{rows}</table></body></html>
    """

@app.route("/admin/new", methods=["GET","POST"])
@login_required
def new_article():
    if request.method=="POST":
        articles = load_articles()
        new_id = max([a["id"] for a in articles], default=0)+1
        art = {{
            "id": new_id,
            "title": request.form.get("title"),
            "category": request.form.get("category"),
            "summary": request.form.get("summary"),
            "content": request.form.get("content"),
            "author": request.form.get("author","فتاح كهلي"),
            "tags": request.form.get("tags",""),
            "image": "",
            "date": datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),
            "views": 0
        }}
        articles.append(art)
        save_articles(articles)
        return redirect("/admin")
    return """
    <html dir="rtl"><head><meta charset="UTF-8"><style>body{font-family:system-ui;padding:20px;max-width:700px;margin:auto}input,select,textarea{width:100%;padding:10px;margin:6px 0}button{padding:12px;background:#c41e1e;color:#fff;border:none;width:100%}</style></head><body>
    <h2>مقال جديد</h2><form method="post">
    <input name="title" placeholder="عنوان المقال" required>
    <select name="category"><option>عاجل</option><option>سياسة محلية</option><option>سياسة دولية</option><option>ملفات وتقارير</option><option>مقالات رأي</option><option>اقتصاد وسياسة</option></select>
    <input name="summary" placeholder="ملخص قصير للظهور في القائمة">
    <textarea name="content" rows="12" placeholder="نص المقال الكامل..." required></textarea>
    <input name="author" placeholder="الكاتب - فتاح كهلي">
    <input name="tags" placeholder="وسوم: اليمن, عدن, تحليل">
    <button>نشر الآن</button></form></body></html>
    """

@app.route("/admin/edit/<int:id>", methods=["GET","POST"])
@login_required
def edit_article(id):
    articles = load_articles()
    art = next((a for a in articles if a["id"]==id), None)
    if not art: return "غير موجود"
    if request.method=="POST":
        art.update({"title":request.form.get("title"),"category":request.form.get("category"),"summary":request.form.get("summary"),"content":request.form.get("content"),"author":request.form.get("author"),"tags":request.form.get("tags")})
        save_articles(articles)
        return redirect("/admin")
    return f"""
    <html dir="rtl"><head><meta charset="UTF-8"><style>body{{font-family:system-ui;padding:20px;max-width:700px;margin:auto}}input,select,textarea{{width:100%;padding:10px;margin:6px 0}}button{{padding:12px;background:#c41e1e;color:#fff;border:none;width:100%}}</style></head><body>
    <h2>تعديل مقال {id}</h2><form method="post">
    <input name="title" value="{art['title']}" required>
    <select name="category"><option selected>{art['category']}</option><option>عاجل</option><option>سياسة محلية</option><option>سياسة دولية</option><option>ملفات وتقارير</option><option>مقالات رأي</option></select>
    <input name="summary" value="{art['summary']}">
    <textarea name="content" rows="12" required>{art['content']}</textarea>
    <input name="author" value="{art['author']}">
    <input name="tags" value="{art['tags']}">
    <button>حفظ</button></form></body></html>
    """

@app.route("/admin/delete/<int:id>")
@login_required
def delete_article(id):
    articles = [a for a in load_articles() if a["id"]!=id]
    save_articles(articles)
    return redirect("/admin")

@app.route("/admin/logout")
def logout():
    session.clear()
    return redirect("/")

if __name__=="__main__":
    app.run(host="0.0.0.0", port=5000)
