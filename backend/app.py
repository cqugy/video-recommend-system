from flask import Flask, request, jsonify, session
from flask_cors import CORS
import pymysql

app = Flask(__name__)

CORS(app, supports_credentials=True)
app.config['CORS_HEADERS'] = 'Content-Type'
app.secret_key = "video_recommend_abc123"

DB_CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "123456",
    "database": "video_system",
    "charset": "utf8mb4"
}

def get_db():
    return pymysql.connect(**DB_CONFIG)

# ---------------------
# 导入推荐系统模块（必须加）
# ---------------------
from utils.recommend import recommend_videos

# ---------------------
# 登录
# ---------------------
@app.route('/login', methods=['POST'])
def login():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"code": 400, "msg": "账号密码不能为空"})

    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM user WHERE username=%s AND password=%s", (username, password))
    user = cursor.fetchone()
    cursor.close()
    db.close()

    if not user:
        return jsonify({"code": 400, "msg": "账号或密码错误"})

    session['user_id'] = user['id']
    return jsonify({"code": 200, "msg": "登录成功", "user_id": user['id']})

# ---------------------
# 注册
# ---------------------
@app.route('/register', methods=['POST'])
def register():
    data = request.json
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"code": 400, "msg": "账号密码不能为空"})

    if len(username) != 6:
        return jsonify({"code": 400, "msg": "账号必须是6位数字"})

    db = get_db()
    cursor = db.cursor()

    try:
        cursor.execute("SELECT id FROM user WHERE username=%s", (username,))
        if cursor.fetchone():
            return jsonify({"code": 400, "msg": "账号已存在"})

        cursor.execute(
            "INSERT INTO user (username, password) VALUES (%s, %s)",
            (username, password)
        )
        db.commit()
    except Exception as e:
        db.rollback()
        return jsonify({"code": 500, "msg": "注册失败：" + str(e)})
    finally:
        cursor.close()
        db.close()

    return jsonify({"code": 200, "msg": "注册成功！"})

# ---------------------
# 普通视频
# ---------------------
@app.route('/normal_video')
def normal_video():
    if 'user_id' not in session:
        return jsonify({"code": 401, "msg": "未登录"})
    
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM video LIMIT 10")
    videos = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify(videos)

# ---------------------
# 刷新视频
# ---------------------
@app.route('/refresh_video')
def refresh_video():
    if 'user_id' not in session:
        return jsonify({"code": 401})
    
    db = get_db()
    cursor = db.cursor(pymysql.cursors.DictCursor)
    cursor.execute("SELECT * FROM video ORDER BY RAND() LIMIT 10")
    videos = cursor.fetchall()
    cursor.close()
    db.close()
    return jsonify({"code": 200, "data": videos})

# ---------------------
# 点赞
# ---------------------
@app.route('/like_video', methods=['POST'])
def like_video():
    if 'user_id' not in session:
        return jsonify({"code": 401})
    
    video_id = request.json['video_id']
    user_id = session['user_id']

    db = get_db()
    cursor = db.cursor()

    cursor.execute("INSERT INTO user_behavior (user_id, video_id, behavior_type) VALUES (%s,%s,'like')", (user_id, video_id))
    cursor.execute("UPDATE video SET like_count = like_count + 1 WHERE id=%s", (video_id,))
    
    db.commit()
    cursor.close()
    db.close()
    return jsonify({"code": 200, "msg": "点赞成功"})

# ---------------------
# ✅ 推荐视频（已按要求改成推荐系统）
# ---------------------
@app.route('/recommend_video')
def recommend_video():
    if 'user_id' not in session:
        return jsonify({"code": 401})

    user_id = session['user_id']

    # 调用推荐系统算法
    videos = recommend_videos(user_id)

    return jsonify(videos)

# ---------------------
# 观看记录
# ---------------------
@app.route('/watch_video', methods=['POST'])
def watch_video():
    if 'user_id' not in session:
        return jsonify({"code": 401})

    user_id = session['user_id']
    video_id = request.json.get('video_id')

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO user_behavior (user_id, video_id, behavior_type) VALUES (%s,%s,'watch')",
        (user_id, video_id)
    )

    db.commit()
    cursor.close()
    db.close()

    return jsonify({"code": 200})

# ---------------------
# 评论
# ---------------------
@app.route('/comment', methods=['POST'])
def comment():
    if 'user_id' not in session:
        return jsonify({"code": 401})

    user_id = session['user_id']
    video_id = request.json.get('video_id')
    content = request.json.get('content')

    db = get_db()
    cursor = db.cursor()

    cursor.execute(
        "INSERT INTO comment (user_id, video_id, content) VALUES (%s,%s,%s)",
        (user_id, video_id, content)
    )

    db.commit()
    cursor.close()
    db.close()

    return jsonify({"code": 200, "msg": "评论成功"})

# ---------------------
# 修改密码
# ---------------------
@app.route('/update_password', methods=['POST'])
def update_password():
    if 'user_id' not in session:
        return jsonify({"code": 401})

    user_id = session['user_id']
    new_password = request.json.get('password')

    db = get_db()
    cursor = db.cursor()

    cursor.execute("UPDATE user SET password=%s WHERE id=%s", (new_password, user_id))
    db.commit()

    cursor.close()
    db.close()

    return jsonify({"code": 200, "msg": "修改成功"})


if __name__ == '__main__':
    app.run(debug=True)