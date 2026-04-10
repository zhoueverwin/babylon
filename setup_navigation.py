#!/usr/bin/env python3
import os
import re
from pathlib import Path

# 章节信息
chapters = [
    {"num": 1, "file": "babylon_ch1.html", "title": "黄金を求める男"},
    {"num": 2, "file": "babylon_ch2.html", "title": "バビロンの大金持ちたち"},
    {"num": 3, "file": "babylon_ch3.html", "title": "黄金を得る方法"},
    {"num": 4, "file": "babylon_ch4.html", "title": "黄金を増やす法則"},
    {"num": 5, "file": "babylon_ch5.html", "title": "黄金を守る方法"},
    {"num": 6, "file": "babylon_ch6.html", "title": "黄金と幸運"},
    {"num": 7, "file": "babylon_ch7.html", "title": "黄金の借金"},
    {"num": 8, "file": "babylon_ch8.html", "title": "黄金を手に入れた人"},
    {"num": 9, "file": "babylon_ch9.html", "title": "黄金と家族"},
    {"num": 10, "file": "babylon_ch10_final.html", "title": "バビロンで最も幸運な男"},
]

def update_chapter_nav(chapter_info):
    """为章节添加导航按钮"""
    filepath = Path(chapter_info["file"])

    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 找到footer部分并替换navigation按钮
    num = chapter_info["num"]

    if num == 1:
        # 第一章：只有下一章
        next_file = chapters[1]["file"]
        nav_button = f'''<button class="next-btn" onclick="window.location.href='{next_file}'">次の章へ：{chapters[1]["title"]}<svg width="18" height="18" viewBox="0 0 18 18" fill="none"><path d="M6 3l6 6-6 6" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button>'''
    elif num == 10:
        # 最后一章：只有上一章 + 返回首页
        prev_file = chapters[num-2]["file"]
        nav_button = f'''<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;">
  <button class="next-btn" onclick="window.location.href='{prev_file}'" style="background:rgba(201,168,76,.7);"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" style="transform:scaleX(-1)"><path d="M6 3l6 6-6 6" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>前の章へ</button>
  <button class="next-btn" onclick="window.location.href='index.html'" style="background:rgba(201,168,76,.7);">目次に戻る<svg width="18" height="18" viewBox="0 0 18 18" fill="none"><path d="M6 3l6 6-6 6" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
</div>'''
    else:
        # 中间章节：上一章 + 下一章
        prev_file = chapters[num-2]["file"]
        next_file = chapters[num]["file"]
        nav_button = f'''<div style="display:flex;gap:10px;justify-content:center;flex-wrap:wrap;">
  <button class="next-btn" onclick="window.location.href='{prev_file}'" style="background:rgba(201,168,76,.7);"><svg width="18" height="18" viewBox="0 0 18 18" fill="none" style="transform:scaleX(-1)"><path d="M6 3l6 6-6 6" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg>前の章へ</button>
  <button class="next-btn" onclick="window.location.href='{next_file}'">次の章へ：{chapters[num]["title"]}<svg width="18" height="18" viewBox="0 0 18 18" fill="none"><path d="M6 3l6 6-6 6" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/></svg></button>
</div>'''

    # 替换footer中的button
    footer_pattern = r'<footer class="foot">\s*<button class="next-btn".*?</button>'
    content_new = re.sub(footer_pattern, f'<footer class="foot">\n  {nav_button}', content, flags=re.DOTALL)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content_new)

    print(f"✅ {chapter_info['file']} - 导航更新完成")

# 更新所有章节
for ch in chapters:
    update_chapter_nav(ch)

print("\n🎉 所有章节的导航已更新！")
