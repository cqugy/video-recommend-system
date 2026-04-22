from utils.db import query

# =========================
# 1️⃣ 内容推荐（标签）
# =========================
def get_user_like_tags(user_id):
    sql = """
    SELECT v.tags
    FROM user_behavior ub
    JOIN video v ON ub.video_id = v.id
    WHERE ub.user_id = %s AND ub.behavior_type = 'like'
    """
    rows = query(sql, (user_id,))

    tag_count = {}
    for row in rows:
        if row["tags"]:
            tags = row["tags"].split(",")
            for t in tags:
                tag_count[t] = tag_count.get(t, 0) + 2   # 👍 点赞权重高

    return sorted(tag_count, key=tag_count.get, reverse=True)[:3]


def content_based(user_id):
    tags = get_user_like_tags(user_id)

    if not tags:
        return []

    condition = " OR ".join(["tags LIKE %s"] * len(tags))
    params = [f"%{t}%" for t in tags]

    sql = f"SELECT * FROM video WHERE {condition} LIMIT 10"
    return query(sql, params)


# =========================
# 2️⃣ 协同过滤（核心升级）
# =========================
def collaborative_filter(user_id):
    sql = """
    SELECT v.*
    FROM user_behavior ub1
    JOIN user_behavior ub2
      ON ub1.video_id = ub2.video_id
     AND ub1.user_id != ub2.user_id
    JOIN video v ON ub2.video_id = v.id
    WHERE ub1.user_id = %s
    GROUP BY ub2.video_id
    ORDER BY COUNT(*) DESC
    LIMIT 10
    """
    return query(sql, (user_id,))


# =========================
# 3️⃣ 热门推荐
# =========================
def hot_videos():
    sql = "SELECT * FROM video ORDER BY like_count DESC LIMIT 10"
    return query(sql)


# =========================
# 4️⃣ 混合推荐（最终）
# =========================
def recommend_videos(user_id):

    # 1. 三种推荐
    content_list = content_based(user_id)
    cf_list = collaborative_filter(user_id)
    hot_list = hot_videos()

    # 2. 打分系统（关键！）
    score_map = {}

    def add_score(videos, score):
        for v in videos:
            vid = v['id']
            if vid not in score_map:
                score_map[vid] = {"video": v, "score": 0}
            score_map[vid]["score"] += score

    add_score(content_list, 4)   # 内容推荐权重
    add_score(cf_list, 4)        # 协同过滤权重
    add_score(hot_list, 2)       # 热门权重

    # 3. 排序
    sorted_list = sorted(score_map.values(), key=lambda x: x["score"], reverse=True)

    # 4. 返回结果
    return [item["video"] for item in sorted_list[:10]]