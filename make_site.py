#!/usr/bin/env python3
"""Generate the dl.koura.top index page from the APKs present in this directory."""
import hashlib
import os

APPS = [
    {
        "file": "moslehathy-technician.apk",
        "title": "المصلحتي - تطبيق الصنايعي",
        "desc": "للفنيين: استقبل طلبات الشغل، وافق أو ارفض، حدّد وقت الوصول، واقفل الطلب لما تخلص.",
        "pkg": "com.koura.moslehathy.technician",
        "privacy": "https://koura.top/moslehathy/privacy",
        "terms": "https://koura.top/moslehathy/terms",
    },
    {
        "file": "moslehathy-customer.apk",
        "title": "المصلحتي - تطبيق العميل",
        "desc": "للعملاء: اطلب صنايعي، تابع الطلب خطوة بخطوة، وادفع للصنايعي مباشرة.",
        "pkg": "com.koura.moslehathy",
        "privacy": "https://koura.top/moslehathy/privacy",
        "terms": "https://koura.top/moslehathy/terms",
    },
    {
        "file": "sportak-captain.apk",
        "title": "سبورتاك كابتن",
        "desc": "للكباتن: باقاتك، متدربينك، برامجهم، تأكيد الدفع، ومتابعتهم اليومية في مكان واحد.",
        "pkg": "com.sportak.captain",
        "privacy": "https://sportak-api-kappa.vercel.app/privacy/captain?lang=ar",
        "terms": "https://sportak-api-kappa.vercel.app/terms/captain?lang=ar",
    },
    {
        "file": "sportak-client.apk",
        "title": "سبورتاك",
        "desc": "للمتدربين: كابتنك الشخصي، برنامج تمرين وأكل، متابعة قياسات، وشات مباشر.",
        "pkg": "com.sportak.client",
        "privacy": "https://sportak-api-kappa.vercel.app/privacy/client?lang=ar",
        "terms": "https://sportak-api-kappa.vercel.app/terms/client?lang=ar",
    },
]


def human(n):
    return f"{n / (1024 * 1024):.1f} ميجابايت"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


rows = []
for app in APPS:
    if not os.path.exists(app["file"]):
        continue
    size = os.path.getsize(app["file"])
    digest = sha256(app["file"])
    rows.append(
        f"""    <div class="card">
      <h2>{app['title']}</h2>
      <p>{app['desc']}</p>
      <a class="btn" href="{app['file']}" download>نزّل التطبيق ({human(size)})</a>
      <dl>
        <dt>اسم الحزمة</dt><dd dir="ltr">{app['pkg']}</dd>
        <dt>الحجم</dt><dd>{human(size)}</dd>
        <dt>SHA-256</dt><dd class="hash" dir="ltr">{digest}</dd>
      </dl>
      <p class="legal"><a href="{app['privacy']}">سياسة الخصوصية</a> · <a href="{app['terms']}">الشروط والأحكام</a></p>
    </div>"""
    )

html = f"""<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>KOURA - تحميل التطبيقات</title>
<meta name="description" content="تحميل تطبيقات المصلحتي وسبورتاك: تطبيق الصنايعي والعميل، وسبورتاك كابتن وسبورتاك للمتدربين.">
<style>
  :root {{ color-scheme: light; }}
  * {{ box-sizing: border-box; }}
  body {{
    margin: 0; padding: 32px 20px 56px;
    font-family: "Cairo", "Segoe UI", Tahoma, system-ui, sans-serif;
    background: #f6f7f9; color: #16202c; line-height: 1.7;
  }}
  .wrap {{ max-width: 760px; margin: 0 auto; }}
  header {{ text-align: center; margin-bottom: 28px; }}
  header img {{ width: 96px; height: 96px; border-radius: 24px; }}
  h1 {{ font-size: 26px; margin: 12px 0 4px; }}
  .sub {{ color: #5c6b7a; margin: 0; font-size: 15px; }}
  .card {{
    background: #fff; border: 1px solid #e3e7ec; border-radius: 16px;
    padding: 20px; margin-bottom: 18px;
  }}
  .card h2 {{ font-size: 19px; margin: 0 0 6px; }}
  .card p {{ margin: 0 0 14px; color: #465565; font-size: 15px; }}
  .btn {{
    display: inline-block; background: #1f6feb; color: #fff; text-decoration: none;
    padding: 12px 22px; border-radius: 10px; font-weight: 700; font-size: 15px;
  }}
  dl {{ display: grid; grid-template-columns: auto 1fr; gap: 4px 14px; margin: 16px 0 0; font-size: 13px; }}
  dt {{ color: #5c6b7a; }}
  dd {{ margin: 0; }}
  .hash {{ font-family: ui-monospace, Menlo, monospace; font-size: 11px; word-break: break-all; }}
  .card p.legal {{ margin: 14px 0 0; font-size: 13px; }}
  .card p.legal a {{ color: #1f6feb; text-decoration: none; }}
  .note {{ background: #fff8e6; border: 1px solid #f0dca8; border-radius: 12px; padding: 14px 16px; font-size: 14px; }}
  footer {{ text-align: center; margin-top: 30px; font-size: 13px; color: #5c6b7a; }}
  footer a {{ color: #1f6feb; text-decoration: none; }}
</style>
</head>
<body>
<div class="wrap">
  <header>
    <img src="logo.png" alt="KOURA">
    <h1>تطبيقات KOURA</h1>
    <p class="sub">نزّل تطبيقات KOURA مباشرة على الموبايل</p>
  </header>
{chr(10).join(rows)}
  <div class="note">
    التطبيقات بتتثبت من الملف مباشرة (مش من Google Play). لما تفتح الملف على الموبايل،
    اسمح لـ"تثبيت تطبيقات من مصادر غير معروفة" للمتصفح أو لمدير الملفات اللي بتفتح منه.
  </div>
  <footer>
    <p>المصلحتي: <a href="https://koura.top/moslehathy/privacy">سياسة الخصوصية</a> · <a href="https://koura.top/moslehathy/terms">الشروط والأحكام</a></p>
    <p>سبورتاك: <a href="https://sportak-api-kappa.vercel.app/privacy/client?lang=ar">سياسة الخصوصية</a> · <a href="https://sportak-api-kappa.vercel.app/terms/client?lang=ar">الشروط والأحكام</a></p>
    <p>تم التطوير بواسطة KOURA · <a href="https://koura.top">koura.top</a></p>
  </footer>
</div>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as fh:
    fh.write(html)
print(f"wrote index.html with {len(rows)} app(s)")
