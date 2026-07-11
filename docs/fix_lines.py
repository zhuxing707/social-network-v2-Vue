#!/usr/bin/env python3
"""Fix line numbers for posts.js references in gen_user_doc.py"""
import re

path = r"C:\Users\xing\.openclaw\workspace\social-network-v2\docs\gen_user_doc.py"
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

replacements = [
    # Line numbers in the text
    ('posts.js 第91-106行，按照 ①→②→③→④→⑤ 的顺序讲清楚。',
     'posts.js 第136-156行，按照 ①→②→③→④→⑤ 的顺序讲清楚。'),
    ('posts.js toggleLike 第100行',
     'posts.js toggleLike 第146行'),
    ('posts.js addComment 第115行',
     'posts.js addComment 第164行'),
    ("('发布动态', 'posts.js 的 publishPost action', 'src/store/posts.js', '第73-87行'),",
     "('发布动态', 'posts.js 的 publishPost action', 'src/store/posts.js', '第106-119行'),"),
    ("('动态流加载在哪', 'posts.js 的 loadFeed action', 'src/store/posts.js', '第28-55行'),",
     "('动态流加载在哪', 'posts.js 的 loadFeed action', 'src/store/posts.js', '第38-80行'),"),
    ("('点赞在哪', 'posts.js 的 toggleLike action', 'src/store/posts.js', '第91-106行'),",
     "('点赞在哪', 'posts.js 的 toggleLike action', 'src/store/posts.js', '第136-156行'),"),
    ("('评论在哪', 'posts.js 的 addComment action', 'src/store/posts.js', '第108-117行'),",
     "('评论在哪', 'posts.js 的 addComment action', 'src/store/posts.js', '第157-171行'),"),
    ('posts.js loadFeed 中 visibleIds 只包含 user.id + 好友ID（第37-40行）。',
     'posts.js loadFeed 中 visibleIds 只包含 user.id + 好友ID（第52-57行）。'),
    ('删除时级联删除点赞和评论（posts.js 第84-88行），不能恢复。',
     '删除时级联删除点赞和评论（posts.js 第127-131行），不能恢复。'),
    ('看 posts.js 第99行：if (post.userId !== user.id) 有判断，不会给自己发通知。',
     '看 posts.js 第146行（toggleLike）和第164行（addComment）：if (post.userId !== user.id) 有判断，不会给自己发通知。'),
    ('commit("ADD_COMMENT") 在 POST 完成后立即执行（posts.js 第113行）。',
     'commit("ADD_COMMENT") 在 POST 完成后立即执行（posts.js 第162行）。'),
    ('toggleLike 中生成通知的代码就在 posts.js 的 99-103 行',
     'toggleLike 中生成通知的代码就在 posts.js 的 146-150 行'),
]

for old, new in replacements:
    count = content.count(old)
    if count > 0:
        content = content.replace(old, new)
        print(f"Fixed ({count}x): {old[:50]}...")
    else:
        print(f"NOT FOUND: {old[:50]}...")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)
print("Done")
