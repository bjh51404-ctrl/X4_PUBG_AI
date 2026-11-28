from flask import Flask, render_template_string, request

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>X4 PUBG AI</title>
<style>
body {
    background:#101522;
    color:white;
    font-family:Arial;
    padding:20px;
}
.container {
    max-width:600px;
    margin:auto;
    background:#1c2638;
    padding:22px;
    border-radius:15px;
}
h1 {color:#45d6a0}
textarea {
    width:100%;
    height:110px;
    border-radius:8px;
    padding:10px;
    box-sizing:border-box;
}
button {
    background:#45d6a0;
    padding:12px;
    border:0;
    border-radius:8px;
    margin-top:12px;
    width:100%;
    font-weight:bold;
}
</style>
</head>
<body>
<div class="container">
<h1>X4 PUBG AI</h1>
<p>لوحة تجهيز محتوى ببجي</p>
<form method="POST">
<label>موضوع الفيديو:</label>
<textarea name="topic" placeholder="اكتب موضوع فيديو ببجي"></textarea>
<button type="submit">تجهيز فكرة الفيديو</button>
</form>
{% if topic %}
<h3>معاينة الفكرة</h3>
<p>{{ topic }}</p>
<p>الحالة: بانتظار موافقتك</p>
{% endif %}
</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    topic = request.form.get("topic", "")
    return render_template_string(HTML, topic=topic)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
