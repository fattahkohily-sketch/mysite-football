from flask import Flask, request, redirect, session
import sqlite3
app = Flask(__name__)
app.secret_key = 'working_final_2026'
conn = sqlite3.connect('football.db')
conn.execute('CREATE TABLE IF NOT EXISTS users (email TEXT PRIMARY KEY, password TEXT)')
conn.commit(); conn.close()

PAGE = """
<html dir="rtl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<script src="https://cdn.tailwindcss.com"></script>
<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@600;800;900&display=swap" rel="stylesheet">
<style>body{font-family:Cairo;background:#080B14} .live{animation:pulse 1s infinite} @keyframes pulse{0%,100%{opacity:1}50%{opacity:.3}}
.tab-active{background:#00E6FF;color:black!important;font-weight:900} .nav-active{color:#00E6FF!important} .nav-active svg{stroke:#00E6FF}
.count-box{background:#121A2A;border:1px solid #1E2A3D;border-radius:14px;padding:12px 6px;text-align:center;min-width:60px}</style>
</head>
<body class="text-white pb-20">
<div id="ticker" class="sticky top-0 z-50 bg-[#0A0E1A] border-b border-[#1B2332] px-3 py-2 flex gap-3 overflow-x-auto text-[11px] whitespace-nowrap">
<span class="bg-[#FF3142]/10 text-[#FF3142] border border-[#FF3142]/20 px-2.5 py-1 rounded-full font-bold">LIVE</span>
<span>🔴 HIL 2-1 NSR • 78'</span><span>MCI 3-1 ARS • 92'</span><span>RMA 0-0 FCB • 22:00</span>
</div>

<div id="view-matches">
<div class="px-4 py-3 bg-[#080B14] border-b border-[#1B2332]"><div class="text-[11px] text-[#8A94A6]">🏴󠁧󠁢󠁥󠁮󠁧󠁿 الدوري الإنجليزي • الجولة 12 • Hill Dickinson Stadium</div></div>
<div class="p-4 flex justify-between items-center bg-[#0F1524]">
<div class="text-center"><div class="w-14 h-14 rounded-full bg-gradient-to-br from-red-600 to-red-900 flex items-center justify-center font-black text-xl mx-auto shadow-lg shadow-red-900/30">L</div><div class="mt-2 font-bold text-sm">Liverpool</div><div class="text-[10px] text-[#8A94A6]">LIV</div></div>
<div class="text-center"><div class="text-[11px] bg-[#1B2332] px-3 py-1 rounded-full">14:30 • اليوم</div><div class="text-2xl font-black mt-2">VS</div><div class="mt-2 text-[10px] bg-[#00E6FF]/10 text-[#00E6FF] border border-[#00E6FF]/20 px-2 py-1 rounded-full">ديربي الميرسيسايد</div></div>
<div class="text-center"><div class="w-14 h-14 rounded-full bg-gradient-to-br from-blue-600 to-blue-900 flex items-center justify-center font-black text-xl mx-auto shadow-lg shadow-blue-900/30">E</div><div class="mt-2 font-bold text-sm">Everton</div><div class="text-[10px] text-[#8A94A6]">EVE</div></div>
</div>

<div class="px-3 py-2 flex gap-2 overflow-x-auto bg-[#080B14] border-b border-[#1B2332]">
<button onclick="showTab('info')" id="btn-info" class="tab-active px-4 py-2 rounded-full text-[13px] whitespace-nowrap">المعلومات</button>
<button onclick="showTab('abs')" id="btn-abs" class="bg-[#121A2A] border border-[#1B2332] px-4 py-2 rounded-full text-[13px] whitespace-nowrap text-[#8A94A6]">الغيابات</button>
<button onclick="showTab('h2h')" id="btn-h2h" class="bg-[#121A2A] border border-[#1B2332] px-4 py-2 rounded-full text-[13px] whitespace-nowrap text-[#8A94A6]">المواجهات</button>
<button onclick="showTab('table')" id="btn-table" class="bg-[#121A2A] border border-[#1B2332] px-4 py-2 rounded-full text-[13px] whitespace-nowrap text-[#8A94A6]">ترتيب</button>
</div>

<div id="tab-info" class="p-3 space-y-3">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4"><div class="flex justify-between items-center mb-3"><span class="text-[13px] font-bold">⏱ العد التنازلي</span><span class="text-[11px] text-[#8A94A6]">تبدأ المباراة</span></div>
<div class="grid grid-cols-4 gap-2"><div class="count-box"><div id="d" class="font-black text-xl">00</div><div class="text-[10px] text-[#8A94A6]">يوم</div></div><div class="count-box"><div id="h" class="font-black text-xl">11</div><div class="text-[10px] text-[#8A94A6]">ساعة</div></div><div class="count-box"><div id="m" class="font-black text-xl">08</div><div class="text-[10px] text-[#8A94A6]">دقيقة</div></div><div class="count-box"><div id="s" class="font-black text-xl">42</div><div class="text-[10px] text-[#8A94A6]">ثانية</div></div></div>
<div class="mt-3 h-1 bg-[#1B2332] rounded-full overflow-hidden"><div class="h-full bg-[#00E6FF] w-[65%]"></div></div></div>

<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4 space-y-3 text-[13px]">
<div class="flex justify-between"><span class="text-[#8A94A6]">📍 الملعب</span><span class="font-bold">Hill Dickinson Stadium<br><span class="text-[11px] text-[#8A94A6]">ليفربول - 52,888 متفرج</span></span></div>
<div class="h-px bg-[#1B2332]"></div>
<div class="flex justify-between"><span class="text-[#8A94A6]">🏁 الحكم</span><span class="font-bold">Michael Oliver<br><span class="text-[11px] text-[#8A94A6]">إنجليزي - 42 سنة</span></span></div>
<div class="h-px bg-[#1B2332]"></div>
<div class="flex justify-between"><span class="text-[#8A94A6]">🎯 الجولة</span><span class="font-bold">الجولة 12<br><span class="text-[11px] text-[#8A94A6]">الدوري الإنجليزي الممتاز</span></span></div>
<div class="h-px bg-[#1B2332]"></div>
<div class="flex justify-between"><span class="text-[#8A94A6]">📺 القناة</span><span class="bg-[#5F2EEA] text-white px-3 py-1 rounded-full text-[11px]">beIN SPORTS 1</span></div>
</div>
<div class="bg-black border border-[#1B2332] rounded-[18px] p-4 text-center"><div class="font-black">تابع حسابنا على <span class="text-white bg-blue-600 px-1 rounded">X</span></div><div class="mt-2">⚽🔥</div></div>
</div>

<div id="tab-abs" class="p-3 space-y-3 hidden">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4"><div class="font-bold mb-3">الغيابات (1)</div>
<div class="flex justify-between items-center bg-[#080B14] p-3 rounded-xl"><div><div class="font-bold">جاك غريليش</div><div class="text-[11px] text-[#8A94A6]">(إيقاف)</div></div><div class="w-10 h-10 rounded-full bg-gray-600"></div></div></div>
</div>

<div id="tab-h2h" class="p-3 space-y-3 hidden">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4">
<div class="grid grid-cols-3 text-center"><div><div class="text-[#8A94A6] text-[11px]">إيفرتون</div><div class="font-black text-2xl">1</div><div class="text-[11px]">فوز</div><div class="mt-2 font-bold">7 أهداف</div></div><div><div class="text-[#8A94A6] text-[11px]">تعادلات</div><div class="font-black text-2xl">2</div></div><div><div class="text-[#8A94A6] text-[11px]">ليفربول</div><div class="font-black text-2xl">7</div><div class="text-[11px]">فوز</div><div class="mt-2 font-bold">17 هدف</div></div></div>
<div class="mt-4"><div class="flex justify-between text-[11px] mb-1"><span>13%</span><span>نسبة الانتصارات</span><span>88%</span></div><div class="h-1.5 bg-[#1B2332] rounded-full flex"><div class="bg-blue-600 h-full rounded-full" style="width:13%"></div><div class="bg-red-600 h-full rounded-full ml-auto" style="width:88%"></div></div></div>
<div class="mt-4 space-y-2 text-[12px]"><div class="flex justify-between bg-[#080B14] p-2 rounded-lg"><span>إيفرتون 1-2 ليفربول</span><span class="text-[#8A94A6]">أبريل 2026</span></div><div class="flex justify-between bg-[#080B14] p-2 rounded-lg"><span>ليفربول 1-2 إيفرتون</span><span class="text-[#8A94A6]">سبتمبر 2025</span></div></div>
</div>
</div>

<div id="tab-table" class="p-3 hidden">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4">
<div class="flex gap-2 mb-3"><button class="bg-[#00E6FF] text-black px-4 py-1.5 rounded-full text-[12px] font-bold">ترتيب</button><button class="bg-[#1B2332] px-4 py-1.5 rounded-full text-[12px]">هدافين</button><button class="bg-[#1B2332] px-4 py-1.5 rounded-full text-[12px]">صانعين</button></div>
<div class="text-[11px] space-y-2"><div class="flex justify-between font-bold text-[#8A94A6] border-b border-[#1B2332] pb-2"><span>فريق</span><span>ل ف ت خ +/- نقاط</span></div>
<div class="flex justify-between"><span>1. أرسنال</span><span>11 9 1 1 7:17 10 28</span></div><div class="flex justify-between"><span>2. برايتون</span><span>11 7 1 3 9:26 17 22</span></div><div class="flex justify-between"><span>3. مان سيتي</span><span>11 7 1 3 14:22 8 22</span></div><div class="flex justify-between"><span>4. ليفربول</span><span>11 6 3 2 10:18 8 21</span></div>
</div></div>
</div>
</div>

<div id="view-teams" class="hidden p-4 space-y-3">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4"><h3 class="font-bold">⭐ فرقي المفضلة</h3>
<div class="mt-3 space-y-2"><div class="flex justify-between bg-[#080B14] p-3 rounded-xl"><span>🔴 ليفربول</span><span class="text-[#00E6FF]">متابع ✓</span></div><div class="flex justify-between bg-[#080B14] p-3 rounded-xl"><span>🔵 إيفرتون</span><span>متابعة +</span></div><div class="flex justify-between bg-[#080B14] p-3 rounded-xl"><span>🔵 الهلال</span><span>متابعة +</span></div></div></div>
</div>

<div id="view-leagues" class="hidden p-4 grid grid-cols-2 gap-3">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4 text-center"><div class="text-2xl">🇸🇦</div><div class="font-bold text-sm mt-1">روشن</div><div class="text-[11px] text-[#8A94A6]">12 مباراة</div></div>
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4 text-center"><div class="text-2xl">🏴󠁧󠁢󠁥󠁮󠁧󠁿</div><div class="font-bold text-sm mt-1">Premier League</div><div class="text-[11px] text-[#8A94A6]">10 مباريات</div></div>
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4 text-center"><div class="text-2xl">🇪🇸</div><div class="font-bold text-sm mt-1">La Liga</div><div class="text-[11px] text-[#8A94A6]">8 مباريات</div></div>
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4 text-center"><div class="text-2xl">🇪🇺</div><div class="font-bold text-sm mt-1">UCL</div><div class="text-[11px] text-[#8A94A6]">4 مباريات</div></div>
</div>

<div id="view-news" class="hidden p-4 space-y-3">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4"><div class="font-bold text-sm">🔥 ديربي الميرسيسايد يشتعل قبل القمة</div><div class="text-[11px] text-[#8A94A6] mt-1">إيفرتون يستضيف ليفربول في Hill Dickinson...</div></div>
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4"><div class="font-bold text-sm">❌ غريليش يغيب عن الديربي</div><div class="text-[11px] text-[#8A94A6] mt-1">بسبب الإيقاف...</div></div>
</div>

<div id="view-more" class="hidden p-4 space-y-3">
<div class="bg-[#121A2A] border border-[#1B2332] rounded-[18px] p-4 space-y-3 text-sm"><a class="block">🔒 سياسة الخصوصية</a><a class="block">ℹ️ عن الموقع</a><a class="block">📩 اتصل بنا</a><a class="block">⭐ شارك التطبيق</a></div>
</div>

<!-- BOTTOM NAV - WORKING -->
<div class="fixed bottom-0 left-0 right-0 bg-[#0A0E1A]/95 backdrop-blur-xl border-t border-[#1B2332] px-2 py-2 flex justify-around text-[11px]">
<button onclick="showView('matches')" id="nav-matches" class="nav-active flex flex-col items-center gap-1"><span>⚽</span>مباريات</button>
<button onclick="showView('teams')" id="nav-teams" class="flex flex-col items-center gap-1 text-[#8A94A6]"><span>❤️</span>فرقي</button>
<button onclick="showView('leagues')" id="nav-leagues" class="flex flex-col items-center gap-1 text-[#8A94A6]"><span>🏆</span>بطولات</button>
<button onclick="showView('news')" id="nav-news" class="flex flex-col items-center gap-1 text-[#8A94A6]"><span>📰</span>أخبار</button>
<button onclick="showView('more')" id="nav-more" class="flex flex-col items-center gap-1 text-[#8A94A6]"><span>⋯</span>المزيد</button>
</div>

<script>
let sec=42; setInterval(()=>{sec--; if(sec<0)sec=59; document.getElementById('s').innerText=String(sec).padStart(2,'0');},1000);
function showTab(t){document.getElementById('tab-info').classList.add('hidden');document.getElementById('tab-abs').classList.add('hidden');document.getElementById('tab-h2h').classList.add('hidden');document.getElementById('tab-table').classList.add('hidden');document.getElementById('tab-'+t).classList.remove('hidden');document.querySelectorAll('[id^=btn-]').forEach(b=>{b.className='bg-[#121A2A] border border-[#1B2332] px-4 py-2 rounded-full text-[13px] whitespace-nowrap text-[#8A94A6]'});document.getElementById('btn-'+t).className='tab-active px-4 py-2 rounded-full text-[13px] whitespace-nowrap';}
function showView(v){['matches','teams','leagues','news','more'].forEach(x=>{document.getElementById('view-'+x).classList.add('hidden');document.getElementById('nav-'+x).classList.remove('nav-active');document.getElementById('nav-'+x).classList.add('text-[#8A94A6]')});document.getElementById('view-'+v).classList.remove('hidden');document.getElementById('nav-'+v).classList.add('nav-active');document.getElementById('nav-'+v).classList.remove('text-[#8A94A6]')}
</script>
</body></html>
"""

@app.route('/')
def index():
    if 'user' not in session:
        return """<html dir="rtl"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1"><script src="https://cdn.tailwindcss.com"></script></head>
        <body class="bg-[#080B14] min-h-screen flex items-center justify-center p-4"><div class="bg-[#121A2A] border border-[#1E2A3D] rounded-[24px] p-8 w-full max-w-[360px] text-center">
        <h1 class="text-white text-xl font-black">MySite <span class="text-[#00E6FF]">FOOTBALL PRO</span></h1>
        <form method="POST" action="/login" class="mt-6 space-y-3"><input name="email" placeholder="البريد" required class="w-full bg-[#080B14] border border-[#1B2332] rounded-xl p-3 text-white">
        <input name="password" type="password" placeholder="كلمة المرور" required class="w-full bg-[#080B14] border border-[#1B2332] rounded-xl p-3 text-white">
        <button class="w-full bg-[#00E6FF] text-black font-black rounded-xl p-3">دخول ⚽</button></form></div></body></html>"""
    return PAGE

@app.route('/login', methods=['POST'])
def login():
    e=request.form['email']; p=request.form['password']
    conn=sqlite3.connect('football.db'); conn.execute("INSERT OR IGNORE INTO users VALUES (?,?)",(e,p)); conn.commit(); conn.close()
    session['user']=e; return redirect('/')
@app.route('/logout')
def logout(): session.pop('user',None); return redirect('/')
if __name__=='__main__':
    app.run(host='127.0.0.1', port=8000, debug=True)
