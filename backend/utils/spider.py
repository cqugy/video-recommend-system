import sys
import os
import re
import requests
import time
import random

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from utils.db import query, execute

HEADERS = {
    "User-Agent": "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"
}

VIDEO_CATEGORIES = {
    "美食": [
        "https://v.douyin.com/SwzzlrauNxE/",
        "https://v.douyin.com/3X7zh1Lo2ko/",
        "https://v.douyin.com/_f3AZhRQjjc/",
        "https://v.douyin.com/v7H23Ffae6w/",
        "https://v.douyin.com/Jtaba9mDQz4/",
        "https://v.douyin.com/RXa9ccgT_fw/",
        "https://v.douyin.com/5NoRk6ukQJg/",
        "https://v.douyin.com/adQtpIH-Usc/",
        "https://v.douyin.com/joClBWY9x28/",
    ],
    "运动": [
        "https://v.douyin.com/P-WZTPMDgeI/",
        "https://v.douyin.com/SGN5h84gI9w/",
        "https://v.douyin.com/FaC2hoeo2LM/",
        "https://v.douyin.com/nkWZKJP7aiY/",
        "https://v.douyin.com/veoaXJpkc2k/",
        "https://v.douyin.com/gXdzLsoypwo/",
        "https://v.douyin.com/K_8xGXS4gkY/",
        "https://v.douyin.com/4Wti0iygRWA/",
    ],
    "电影": [
        "https://v.douyin.com/gkcLk60J6rU/",
        "https://v.douyin.com/gmbysDatW-0/",
        "https://v.douyin.com/fF8JL8FZxEo/",
        "https://v.douyin.com/SoxQQ4JsCtE/",
        "https://v.douyin.com/xT2BM-ytmAY/",
        "https://v.douyin.com/nYvgx3hQcxs/",
        "https://v.douyin.com/BotHrl-sefw/",
        "https://v.douyin.com/ew_Z1Y5GsC0/",
        "https://v.douyin.com/d9aX41IEuMc/",
        "https://v.douyin.com/xQZA9RcLWAs/",
    ],
    "二次元": [
        "https://v.douyin.com/7gsSN2z04s8/",
        "https://v.douyin.com/PET1wzQhHCk/",
        "https://v.douyin.com/hj0BmDZaYz4/",
        "https://v.douyin.com/6U3VnlL7soQ/",
        "https://v.douyin.com/Wf39D1GkR_g/",
        "https://v.douyin.com/NGYKB4WGAHw/",
        "https://v.douyin.com/nveaUoHZi40/",
        "https://v.douyin.com/ZMFNpBAKgxk/",
        "https://v.douyin.com/N2ITI9d631c/",
        "https://v.douyin.com/rPV3gJJRAW0/",
        "https://v.douyin.com/cgFob9-cX4M/",
        "https://v.douyin.com/bmzjzi7-lVs/",
        "https://v.douyin.com/dQNaGHrvJmo/",
        "https://v.douyin.com/UHO3x83JOQw/",
    ],
    "情侣": [
        "https://v.douyin.com/y5xOod2gIkM/",
        "https://v.douyin.com/q3G3ezaZVuw/",
        "https://v.douyin.com/vg0HSWfOyXY/",
        "https://v.douyin.com/pUUC-zn70pE/",
        "https://v.douyin.com/BP1DC3kIVvE/",
        "https://v.douyin.com/KCzQgcEv4pc/",
        "https://v.douyin.com/TB5pEDXQMEA/",
        "https://v.douyin.com/PihObbNRrd4/",
        "https://v.douyin.com/b-_2k2XNEXo/",
        "https://v.douyin.com/TdsoDArXuys/",
        "https://v.douyin.com/f1DFwjlnzG4/",
        "https://v.douyin.com/4h7ALuVCzPQ/",
    ],
    "美女": [
        "https://v.douyin.com/av5oU9ygAd8/",
        "https://v.douyin.com/MJSWnxpGYRo/",
        "https://v.douyin.com/FTSiK8fX8nw/",
        "https://v.douyin.com/ZrU8i3lXPUM/",
        "https://v.douyin.com/EsU0gxeX_Yc/",
        "https://v.douyin.com/EI11NcNPP_o/",
        "https://v.douyin.com/XRyxEtI8VPU/",
        "https://v.douyin.com/p0ggjRAmjNA/",
        "https://v.douyin.com/GpkGKw5E4p8/",
        "https://v.douyin.com/ylM32_Mw0bI/",
        "https://v.douyin.com/lz-BZ1Fxm1Q/",
        "https://v.douyin.com/2AtWBecQ2CQ/",
        "https://v.douyin.com/w_2iEhUvJZw/",
    ],
    "电子游戏": [
        "https://v.douyin.com/bwaj7ZlYt0c/",
        "https://v.douyin.com/B-SKYYeTiy0/",
        "https://v.douyin.com/9xBsPqFgojo/",
        "https://v.douyin.com/qAnhbOidpso/",
        "https://v.douyin.com/iVd4MQOq_IU/",
        "https://v.douyin.com/jY9pQ66bcOY/",
        "https://v.douyin.com/G3y3yfeZniM/",
        "https://v.douyin.com/G8mRdAfunl4/",
        "https://v.douyin.com/T-3KgR1bbTk/",
        "https://v.douyin.com/mJ6tGD7arB4/",
        "https://v.douyin.com/39WINtmNn4o/",
    ],
    "王者荣耀": [
        "https://v.douyin.com/oVBg1qKNInk/",
        "https://v.douyin.com/1HEND1T9KfM/",
        "https://v.douyin.com/OzLehCeSo-c/",
        "https://v.douyin.com/TPaU7pLHQQw/",
        "https://v.douyin.com/Rk0Z80yCzKQ/",
        "https://v.douyin.com/SqDbDMnYtoo/",
        "https://v.douyin.com/unh3i-Yjo3Q/",
        "https://v.douyin.com/_kLQPbF9NBc/",
        "https://v.douyin.com/tOX6e1dqG4I/",
        "https://v.douyin.com/ki9Ymn2gPl0/",
    ],
    "搞笑": [
        "https://v.douyin.com/Yc3lmeqmAVw/",
        "https://v.douyin.com/MyQSbmLNusc/",
        "https://v.douyin.com/H4LtD_mdjyI/",
        "https://v.douyin.com/vYMhdyKOyXE/",
        "https://v.douyin.com/wV9ZsayybRs/",
        "https://v.douyin.com/sz0uUGztt5E/",
        "https://v.douyin.com/XN9T5pAB18I/",
        "https://v.douyin.com/pjXiF-7YGiM/",
        "https://v.douyin.com/ESgrxftjYGA/",
        "https://v.douyin.com/DocZpT70tXk/",
    ],
    "萌宠": [
        "https://v.douyin.com/BpalCZ80O2A/",
        "https://v.douyin.com/CznS74gwB4s/",
        "https://v.douyin.com/bF8FZKA4sbo/",
        "https://v.douyin.com/G6iN6dxf8Vo/",
        "https://v.douyin.com/km4pUtb7cZQ/",
        "https://v.douyin.com/Ma0mTiz5D6o/",
        "https://v.douyin.com/afKDd6BfS5Y/",
    ]
}

def is_video_exists(video_url):
    if not video_url:
        return False
    sql = "SELECT id FROM video WHERE video_url = %s"
    return len(query(sql, (video_url,))) > 0

def crawl_real_douyin(short_url, tag):
    try:
        print(f"正在爬取：{short_url}")
        response = requests.get(short_url, headers=HEADERS, allow_redirects=True, timeout=15)
        html = response.text

        title = re.search(r'"desc":"([^"]*?)"', html, re.S)
        author = re.search(r'"nickname":"([^"]*?)"', html, re.S)
        like_count = re.search(r'"digg_count":\s*(\d+)', html)
        cover_url = re.search(r'"cover":"([^"]*?)"', html, re.S)

        title = title.group(1).replace("\\n","").strip() if title else "无标题"
        author = author.group(1).strip() if author else "未知作者"
        like_count = like_count.group(1) if like_count else "0"
        cover_url = cover_url.group(1).replace("\\u002F","/") if cover_url else ""

        video_url = short_url

        # ===================== 核心新增：爬不到真实数据直接跳过！绝不入库脏数据！ =====================
        if title == "无标题" or author == "未知作者":
            print(f"⚠️ 触发抖音反爬，数据为空，跳过不入库！")
            print("-" * 60)
            return
        # ==========================================================================

        if is_video_exists(video_url):
            print(f"✅ 已存在，跳过")
            print("-" * 60)
            return True

        sql = """
        INSERT INTO video
        (title, video_url, cover_url, author, tags, like_count)
        VALUES (%s, %s, %s, %s, %s, %s)
        """
        execute(sql, (title, video_url, cover_url, author, tag, like_count))

        print(f"✅ 入库成功！")
        print(f"标题：{title}")
        print(f"作者：{author}")
        print(f"点赞：{like_count}")
        print(f"分类：{tag}")
        print("-" * 60)
        return True

    except Exception as e:
        print(f"❌ 异常：{str(e)}")
        print("-" * 60)
        return False

def batch_crawl():
    print("=" * 60)
    print("抖音爬虫·终极防反爬版 | 空数据自动跳过，绝不存入脏数据")
    print("=" * 60)

    for tag, urls in VIDEO_CATEGORIES.items():
        print(f"\n===== {tag} =====")
        for url in urls:
            crawl_real_douyin(url, tag)
            # 超长延迟，最大程度防反爬
            time.sleep(random.uniform(3.5, 6))

    print("\n🎉 全部执行完成！")

if __name__ == "__main__":
    batch_crawl()