import sqlite3
from flask import Flask, render_template, request, session, redirect, url_for
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.config["SECRET_KEY"] = "secret_key_nosecondBTC"

DB_PATH = "example.db"  # DB ファイル名


def init_db() -> None:
    """users テーブルを作成する（存在しなければ）。"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(
        """
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            email TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            is_admin INTEGER NOT NULL DEFAULT 0
        )
        """
    )
    conn.commit()
    conn.close()


def initial_admin_account() -> None:
    """管理者アカウントを 1 回だけ作成（既にあれば何もしない）。"""
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()

    admin_email = "niragyunu@sika3.com"
    admin_password = "adminpassword"  # 必要ならここを変更
    pw_hash = generate_password_hash(admin_password)

    cur.execute(
        """
        INSERT OR IGNORE INTO users (email, password_hash, is_admin)
        VALUES (?, ?, 1)
        """,
        (admin_email, pw_hash),
    )

    conn.commit()
    conn.close()


# トップページ
@app.route("/", methods=["GET"])
def home():
    return render_template("home.html")

# 説明ページ
@app.route("/how_to", methods=["GET"])
def how_to():
    return render_template("使い方.html")


#店舗を追加
@app.route("/add_store", methods=["Get"]) 
def add_store():
    return "テスト"

#利用規約
@app.route("/terms",methods=["Get"] )
def terms():
    return "テスト"


#お問い合わせ
@app.route("/contact",methods=["Get"])
def contact():
    return "テスト"


# アカウント登録ページ
@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        # 入力内容を受け取る
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or not password:
            return (
                "メールアドレスとパスワードは必須です <br>"
                "<a href='/register'>戻る</a>"
            )

        try:
            conn = sqlite3.connect(DB_PATH)
            cur = conn.cursor()

            password_hash = generate_password_hash(password)
            cur.execute(
                "INSERT INTO users (email, password_hash) VALUES (?, ?)",
                (email, password_hash),
            )
            conn.commit()
        except sqlite3.IntegrityError:
            # email UNIQUE 制約に違反した場合（すでに登録済み）
            return (
                "このメールアドレスはすでに登録されています <br>"
                "<a href='/register'>戻る</a>"
            )
        finally:
            conn.close()

        return f"登録完了! {email} <br><a href='/login'>ログインへ</a>"

    # GET のとき
    return render_template("register.html")


# ログインページ
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")

        if not email or not password:
            return "メールアドレスかパスワードが正しくありません <br><a href='/login'>戻る</a>"

        # DB からユーザーを探す
        conn = sqlite3.connect(DB_PATH)
        cur = conn.cursor()
        cur.execute(
            "SELECT id, email, password_hash, is_admin FROM users WHERE email = ?",
            (email,),
        )
        row_data = cur.fetchone()
        conn.close()

        if row_data is None:
            return "このメールアドレスは登録されていません <br><a href='/register'>登録へ</a>"

        user_id, db_email, db_password_hash, is_admin = row_data

        if not check_password_hash(db_password_hash, password):
            return "パスワードが違います <br><a href='/login'>戻る</a>"

        # ログイン情報をセッションに保存
        session["email"] = db_email
        session["user_id"] = user_id
        session["is_admin"] = bool(is_admin)

        return f"ログイン成功。{db_email} 様、ようこそ Bitcoin Map JP へ<br><a href='/'>トップへ</a>"

    # GET の場合
    return render_template("login.html")


# ログアウト
@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    return "ログアウトしました <br><a href='/'>戻る</a>"


# 管理者用ページ
@app.route("/admin", methods=["GET"])
def admin():
    # ログインしていない
    if "user_id" not in session:
        return redirect(url_for("login"))

    # 管理者フラグがない
    if not session.get("is_admin"):
        return "403 Forbidden (管理者のみアクセス可能です)"

    # ログイン済み・管理者
    return "管理者ページです。<br><a href='/'>トップへ</a>"


if __name__ == "__main__":
    # アプリ起動前に DB 初期化と管理者作成
    init_db()
    initial_admin_account()
    app.run(debug=True)
