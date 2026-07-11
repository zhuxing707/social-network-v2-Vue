#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成「后端API接口说明」Word 文档
"""

from docx import Document
from docx.shared import Pt, RGBColor, Cm, Inches
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
import os

doc = Document()

# ── 全局字体 ──
style = doc.styles['Normal']
font = style.font
font.name = '微软雅黑'
font.size = Pt(11)
style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

# ── 辅助函数 ──

def add_bold_text(paragraph, text, size=None, color=None):
    r = paragraph.add_run(text)
    r.bold = True
    if size:
        r.font.size = Pt(size)
    if color:
        r.font.color.rgb = color
    return r

def add_code_paragraph(text, lang='json'):
    """模拟代码块的段落（灰色背景留白表示）"""
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Cm(1)
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text)
    r.font.name = 'Consolas'
    r.font.size = Pt(9)
    r.font.color.rgb = RGBColor(0x33, 0x33, 0x33)
    return p

def add_table_with_header(headers, rows, style_name='Light Grid Accent 1'):
    """创建带表头的表格"""
    table = doc.add_table(rows=1 + len(rows), cols=len(headers), style=style_name)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    # 表头
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        r = p.add_run(h)
        r.bold = True
        r.font.size = Pt(10)
    # 数据行
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = ''
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            r.font.size = Pt(9)
    return table

def add_api_method(verb, path, desc):
    """添加一行 API 方法说明"""
    p = doc.add_paragraph()
    # 方法标签
    colors = {
        'GET': RGBColor(0x2E, 0x7D, 0x32),
        'POST': RGBColor(0x1A, 0x73, 0xE8),
        'PATCH': RGBColor(0xF9, 0xA8, 0x25),
        'DELETE': RGBColor(0xD9, 0x2E, 0x2E),
    }
    r = p.add_run(f' {verb} ')
    r.bold = True
    r.font.size = Pt(9)
    r.font.color.rgb = colors.get(verb, RGBColor(0, 0, 0))
    r2 = p.add_run(f'  {path}')
    r2.font.name = 'Consolas'
    r2.font.size = Pt(10)
    if desc:
        p2 = doc.add_paragraph()
        p2.paragraph_format.left_indent = Cm(1.5)
        r3 = p2.add_run(desc)
        r3.font.size = Pt(10)
        r3.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    return p

def add_endpoint_section(title, endpoint):
    """添加一个端点的完整说明"""
    doc.add_heading(f'📦 /{endpoint}', level=2)
    # 自动加载文档
    sections = {
        'users': {
            'desc': '用户数据管理，包含注册、登录、资料编辑等操作。',
            'apis': [
                ('GET', '/users', '获取所有用户列表'),
                ('GET', '/users/{id}', '获取指定用户详情'),
                ('GET', '/users?username={name}', '按用户名精确查询'),
                ('GET', '/users?email={email}', '按邮箱精确查询'),
                ('POST', '/users', '注册新用户（写入用户数据）'),
                ('PATCH', '/users/{id}', '更新用户资料（昵称、简介、头像等）'),
                ('DELETE', '/users/{id}', '删除用户账号'),
            ],
            'req_post': '''{
  "username": "newuser",       // 用户名（不可重复）
  "email": "new@test.com",     // 邮箱（不可重复）
  "password": "123456",        // 密码
  "nickname": "NewUser",       // 昵称（选填，默认同用户名）
  "avatar": "",                // 头像URL（选填）
  "bio": "",                   // 个人简介（选填）
  "gender": "",                // 性别 male/female（选填）
  "birthday": "",              // 生日 YYYY-MM-DD（选填）
  "createdAt": 1718524800000   // 注册时间戳
}''',
            'req_patch': '''{
  "nickname": "新昵称",        // 修改昵称
  "bio": "新的个人简介",       // 修改简介
  "avatar": "https://...",     // 修改头像
  "gender": "male",           // 修改性别
  "birthday": "2000-01-01"    // 修改生日
}''',
            'res_example': '''{
  "id": "1",
  "username": "alice",
  "email": "alice@test.com",
  "password": "123456",
  "nickname": "Alice",
  "avatar": "",
  "bio": "热爱生活的小姐姐 ✨",
  "gender": "female",
  "birthday": "2000-03-15",
  "createdAt": 1718000000000
}''',
        },
        'posts': {
            'desc': '动态管理，支持发布文字和图片动态，支持按用户筛选。',
            'apis': [
                ('GET', '/posts', '获取所有动态（最新在前）'),
                ('GET', '/posts/{id}', '获取指定动态详情'),
                ('GET', '/posts?userId={id}', '获取指定用户的所有动态'),
                ('GET', '/posts?_sort=createdAt&_order=desc', '按时间倒序排列'),
                ('POST', '/posts', '发布新动态'),
                ('DELETE', '/posts/{id}', '删除动态'),
            ],
            'req_post': '''{
  "userId": 1,                 // 发布用户的ID
  "content": "今天天气真好！",  // 动态文字内容
  "image": "https://.../photo.jpg",  // 图片URL（选填）
  "createdAt": 1718524800000   // 发布时间戳
}''',
            'res_example': '''{
  "id": "1",
  "userId": 1,
  "content": "今天天气真好！",
  "image": "https://.../photo.jpg",
  "createdAt": 1718524800000
}''',
        },
        'comments': {
            'desc': '评论管理，每条评论关联一个动态和评论用户。',
            'apis': [
                ('GET', '/comments', '获取所有评论'),
                ('GET', '/comments?postId={id}', '获取指定动态的所有评论'),
                ('POST', '/comments', '添加评论'),
                ('DELETE', '/comments/{id}', '删除评论'),
            ],
            'req_post': '''{
  "postId": 1,                 // 所属动态ID
  "userId": 2,                 // 评论用户ID
  "content": "确实不错！",     // 评论内容
  "createdAt": 1718528400000   // 评论时间戳
}''',
            'res_example': '''{
  "id": "1",
  "postId": 1,
  "userId": 2,
  "content": "确实不错！",
  "createdAt": 1718528400000
}''',
        },
        'likes': {
            'desc': '点赞管理，支持点赞和取消点赞。一个用户对一个动态只能点赞一次。',
            'apis': [
                ('GET', '/likes', '获取所有点赞记录'),
                ('GET', '/likes?postId={id}', '获取指定动态的点赞列表'),
                ('GET', '/likes?postId={id}&userId={id}', '查询用户是否已点赞（有返回即已点赞）'),
                ('POST', '/likes', '点赞'),
                ('DELETE', '/likes/{id}', '取消点赞'),
            ],
            'req_post': '''{
  "postId": 1,                 // 被点赞的动态ID
  "userId": 2,                 // 点赞用户ID
  "createdAt": 1718526600000   // 点赞时间戳
}''',
            'res_example': '''{
  "id": "1",
  "postId": 1,
  "userId": 2,
  "createdAt": 1718526600000
}''',
        },
        'friendships': {
            'desc': '好友关系管理，支持发送好友请求、接受请求、拒绝请求和删除好友。状态机：pending（待处理）→ confirmed（已接受）。',
            'apis': [
                ('GET', '/friendships', '获取所有好友关系'),
                ('GET', '/friendships?fromUserId={id}&status=pending', '查询用户发出的待处理请求'),
                ('GET', '/friendships?toUserId={id}&status=pending', '查询用户收到的好友请求'),
                ('GET', '/friendships?status=confirmed', '已确认的好友关系'),
                ('POST', '/friendships', '发送好友请求'),
                ('PATCH', '/friendships/{id}', '接受好友请求（修改status为confirmed）'),
                ('DELETE', '/friendships/{id}', '删除好友关系/拒绝好友请求'),
            ],
            'req_post': '''{
  "fromUserId": 1,             // 请求发起方用户ID
  "toUserId": 3,               // 请求接收方用户ID
  "status": "pending",         // 初始状态固定为"pending"
  "createdAt": 1718438400000   // 请求时间戳
}''',
            'req_patch': '''{ "status": "confirmed" }  // 接受请求，将状态改为confirmed''',
            'res_example': '''{
  "id": "1",
  "fromUserId": 1,
  "toUserId": 3,
  "status": "pending",         // pending 待处理 / confirmed 已接受
  "createdAt": 1718438400000
}''',
        },
        'notifications': {
            'desc': '通知管理，系统自动创建通知（如有人点赞、评论、发送好友请求时）。支持标记已读和删除。',
            'apis': [
                ('GET', '/notifications', '获取所有通知'),
                ('GET', '/notifications?userId={id}', '获取指定用户的通知'),
                ('GET', '/notifications?userId={id}&read=false', '获取用户未读通知'),
                ('POST', '/notifications', '创建通知（系统自动调用）'),
                ('PATCH', '/notifications/{id}', '标记通知为已读'),
                ('DELETE', '/notifications/{id}', '删除通知'),
            ],
            'req_post': '''{
  "userId": 1,                 // 通知接收方用户ID
  "type": "like",              // 通知类型：like | comment | friend_request
  "fromUserId": 2,             // 触发通知的用户ID
  "fromUsername": "Bob",       // 触发通知的用户名（前端展示用）
  "postId": 4,                 // 关联动态ID（type为like/comment时有值）
  "commentText": null,         // 如果是评论通知，附带评论内容
  "read": false,               // 是否已读
  "createdAt": 1718272800000   // 通知时间戳
}''',
            'req_patch': '''{ "read": true }  // 标记为已读''',
            'res_example': '''{
  "id": "1",
  "userId": 1,
  "type": "like",
  "fromUserId": 2,
  "fromUsername": "Bob",
  "postId": 4,
  "commentText": null,
  "read": false,
  "createdAt": 1718272800000
}''',
        },
        'messages': {
            'desc': '消息管理（预留功能），支持发送和获取私信。当前项目作为预留模块，前端有路由但功能未完整实现。',
            'apis': [
                ('GET', '/messages', '获取所有消息'),
                ('GET', '/messages?senderId={id}&receiverId={id}&_sort=createdAt&_order=asc', '获取两个用户之间的聊天记录'),
                ('POST', '/messages', '发送消息'),
            ],
            'req_post': '''{
  "senderId": 1,               // 发送方用户ID
  "receiverId": 2,             // 接收方用户ID
  "content": "你好！",         // 消息内容
  "createdAt": 1718532000000   // 发送时间戳
}''',
            'res_example': '''{
  "id": "1",
  "senderId": 1,
  "receiverId": 2,
  "content": "你好！",
  "createdAt": 1718532000000
}''',
        },
    }
    info = sections.get(endpoint, {})
    
    p = doc.add_paragraph(info.get('desc', ''))
    
    # API 列表
    doc.add_heading('接口列表', level=3)
    for verb, path, desc in info.get('apis', []):
        add_api_method(verb, path, desc)
    
    # 请求示例
    if info.get('req_post'):
        doc.add_heading('POST 请求体示例', level=3)
        add_code_paragraph(info['req_post'])
    
    if info.get('req_patch'):
        doc.add_heading('PATCH 请求体示例', level=3)
        add_code_paragraph(info['req_patch'])
    
    # 响应示例
    if info.get('res_example'):
        doc.add_heading('响应数据示例', level=3)
        add_code_paragraph(info['res_example'])

# ============================================================
# 封面
# ============================================================
for _ in range(6):
    doc.add_paragraph('')

title_p = doc.add_paragraph()
title_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = title_p.add_run('SocialNet 后端 API 接口说明')
r.bold = True
r.font.size = Pt(26)
r.font.color.rgb = RGBColor(0x1A, 0x73, 0xE8)

sub_p = doc.add_paragraph()
sub_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub_p.add_run('基于 Vue 3 + JSON Server 的社交网络平台')
r.font.size = Pt(14)
r.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

doc.add_paragraph('')

info_p = doc.add_paragraph()
info_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
info_text = [
    ('技术栈：', False),
    ('Vue 3 + Vue CLI 5 + Vue Router 4 + Vuex 4 + Axios + Element Plus + JSON Server', True),
]
for text, bold in info_text:
    r = info_p.add_run(text)
    r.bold = bold
    r.font.size = Pt(11)

ver_p = doc.add_paragraph()
ver_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = ver_p.add_run('文档版本：v1.0 · 2026年')
r.font.size = Pt(10)
r.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

doc.add_page_break()

# ============================================================
# 目录
# ============================================================
doc.add_heading('目录', level=1)
toc_items = [
    '一、概述',
    '二、环境部署与启动',
    '三、API 基础信息',
    '四、数据端点一览',
    '五、接口详细说明',
    '    5.1  /users  — 用户管理',
    '    5.2  /posts  — 动态管理',
    '    5.3  /comments  — 评论管理',
    '    5.4  /likes  — 点赞管理',
    '    5.5  /friendships  — 好友关系管理',
    '    5.6  /notifications  — 通知管理',
    '    5.7  /messages  — 消息管理',
    '六、前端请求完整链路示例',
    '七、数据字段说明',
]
for item in toc_items:
    p = doc.add_paragraph(item)
    p.paragraph_format.space_after = Pt(2)

doc.add_page_break()

# ============================================================
# 一、概述
# ============================================================
doc.add_heading('一、概述', level=1)

doc.add_paragraph(
    'SocialNet 社交网络平台的后端采用 JSON Server 作为 RESTful API 服务。'
    'JSON Server 是一个轻量级的 Node.js 库，可以在极短时间内基于一个 JSON 文件（db.json）'
    '创建完整的 RESTful API，支持标准的 CRUD（增删改查）操作。'
    '该方案非常适合原型开发、课程设计和快速演示场景。')

doc.add_paragraph('后端核心特点：')
bullets = [
    '基于 JSON Server 零代码搭建，无需编写后端逻辑',
    '数据持久化存储在 db.json 文件中',
    '支持 GET/POST/PATCH/DELETE 四种 HTTP 方法',
    '支持按字段筛选（?field=value）、排序（_sort&_order）、分页（_page&_limit）等高级查询',
    '共 7 个数据端点，覆盖社交平台核心业务',
    '前端通过代理配置解决跨域问题',
]
for b in bullets:
    doc.add_paragraph(b, style='List Bullet')

doc.add_paragraph('')
doc.add_paragraph(
    '数据流向示意：',)
add_code_paragraph(
    'Vue 前端（Vuex Store）\n'
    '    │  Axios HTTP 请求\n'
    '    ▼\n'
    'Webpack DevServer 代理（端口 3000 → 3001）\n'
    '    │\n'
    '    ▼\n'
    'JSON Server（端口 3001）\n'
    '    │  读写\n'
    '    ▼\n'
    'db.json（数据持久化文件）')

# ============================================================
# 二、环境部署与启动
# ============================================================
doc.add_heading('二、环境部署与启动', level=1)

doc.add_heading('2.1 前提条件', level=2)
prereqs = [
    'Node.js ≥ 12.x（建议使用 16.x 或 18.x LTS）',
    'npm 或 yarn 包管理器',
]
for p in prereqs:
    doc.add_paragraph(p, style='List Bullet')

doc.add_heading('2.2 启动后端 API 服务', level=2)
doc.add_paragraph('在项目根目录执行以下命令：')
add_code_paragraph('npm run api', 'bash')
doc.add_paragraph('该命令等价于：')
add_code_paragraph('json-server --watch db.json --port 3001', 'bash')
doc.add_paragraph('')
doc.add_paragraph('启动成功后将看到以下输出：')
add_code_paragraph(
    '  \\{^_^}/ hi!\n'
    '\n'
    '  Loading db.json\n'
    '  Done\n'
    '\n'
    '  Resources\n'
    '  http://localhost:3001/users\n'
    '  http://localhost:3001/posts\n'
    '  http://localhost:3001/comments\n'
    '  http://localhost:3001/likes\n'
    '  http://localhost:3001/friendships\n'
    '  http://localhost:3001/notifications\n'
    '  http://localhost:3001/messages\n'
    '\n'
    '  Home\n'
    '  http://localhost:3001\n')

doc.add_heading('2.3 同时启动前端的开发服务器', level=2)
doc.add_paragraph('新开一个终端窗口执行：')
add_code_paragraph('npm run serve', 'bash')
doc.add_paragraph(
    '注意：需要同时启动两个服务。前端开发服务器运行在 localhost:3000，'
    '后端 API 运行在 localhost:3001，两者通过代理配置通信。')

# ============================================================
# 三、API 基础信息
# ============================================================
doc.add_heading('三、API 基础信息', level=1)

doc.add_heading('3.1 基础 URL', level=2)
add_code_paragraph('http://localhost:3001')
doc.add_paragraph(
    '前端通过 /api 前缀代理访问，vue.config.js 中配置了代理将 /api/* 转发到 localhost:3001。'
    '因此在前端代码中实际请求的路径为 /api/users，开发服务器自动去掉 /api 前缀并转发。')

doc.add_heading('3.2 数据格式', level=2)
p = doc.add_paragraph()
r = p.add_run('请求体格式：')
r.bold = True
doc.add_paragraph('所有 POST 和 PATCH 请求使用 application/json 格式。')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('响应格式：')
r.bold = True
doc.add_paragraph('所有响应均为 JSON 格式，返回数组或对象。JSON Server 自动通过 HTTP 状态码表示操作结果：')
status_table = add_table_with_header(
    ['HTTP 状态码', '含义', '说明'],
    [
        ['200 OK', '请求成功', 'GET / PATCH 操作成功返回数据'],
        ['201 Created', '创建成功', 'POST 操作成功'],
        ['204 No Content', '删除成功', 'DELETE 操作成功'],
        ['404 Not Found', '资源不存在', '请求的资源ID不存在'],
    ]
)

doc.add_heading('3.3 默认ID生成', level=2)
doc.add_paragraph(
    'JSON Server 的 POST 请求会自动生成自增数字型 ID（id 字段），无需在请求体中手动传入。'
    '若传入重复 ID 则会覆盖已有数据，因此建议 POST 时不传 id 字段，让系统自动生成。')

doc.add_heading('3.4 筛选与排序', level=2)
p = doc.add_paragraph(
    'JSON Server 内置了丰富的查询能力，前端可通过 URL 参数实现筛选和排序：')

add_table_with_header(
    ['功能', '示例URL', '说明'],
    [
        ['精确筛选', 'GET /users?username=alice', '按字段精确匹配'],
        ['多字段筛选', 'GET /likes?postId=1&userId=2', '多条件 AND 查询'],
        ['排序', 'GET /posts?_sort=createdAt&_order=desc', '按时间降序（最新在前）'],
        ['全文搜索', 'GET /users?q=alice', '在所有字段中搜索关键字'],
        ['关联数据', 'GET /posts/1?_embed=comments', '嵌入关联的评论数据'],
    ]
)

# ============================================================
# 四、数据端点一览
# ============================================================
doc.add_heading('四、数据端点一览', level=1)

doc.add_paragraph(
    '系统共提供 7 个 RESTful 数据端点，覆盖社交网络平台的完整业务数据模型：')

add_table_with_header(
    ['序号', '端点路径', '数据实体', '主要请求方式', '功能说明'],
    [
        ['1', '/users', '用户数据', 'GET/POST/PATCH/DELETE', '用户注册、登录、资料管理'],
        ['2', '/posts', '动态数据', 'GET/POST/DELETE', '动态的发布、浏览、删除'],
        ['3', '/comments', '评论数据', 'GET/POST/DELETE', '动态评论的增删查'],
        ['4', '/likes', '点赞数据', 'GET/POST/DELETE', '点赞/取消点赞'],
        ['5', '/friendships', '好友关系', 'GET/POST/PATCH/DELETE', '好友请求、接受、拒绝、删除'],
        ['6', '/notifications', '通知数据', 'GET/POST/PATCH/DELETE', '通知的创建、读取、清除'],
        ['7', '/messages', '消息数据', 'GET/POST', '私信发送与获取（预留功能）'],
    ]
)

doc.add_paragraph('')
doc.add_paragraph(
    '数据关联关系图：',)

add_code_paragraph(
    'users (1) ────< posts (N)        用户拥有多条动态\n'
    'users (1) ────< comments (N)     用户发表多条评论\n'
    'posts (1) ────< comments (N)     动态有多条评论\n'
    'posts (1) ────< likes (N)        动态有多个点赞\n'
    'users (1) ────< likes (N)        用户点赞多条动态\n'
    'users (N) ────< friendships >── users (N)  好友关系（多对多）\n'
    'users (1) ────< notifications (N)  用户收到多条通知')

# ============================================================
# 五、接口详细说明
# ============================================================
doc.add_heading('五、接口详细说明', level=1)

# 每个端点
for endpoint_name, title_name in [
    ('users', '用户管理'),
    ('posts', '动态管理'),
    ('comments', '评论管理'),
    ('likes', '点赞管理'),
    ('friendships', '好友关系管理'),
    ('notifications', '通知管理'),
    ('messages', '消息管理'),
]:
    add_endpoint_section(title_name, endpoint_name)
    doc.add_paragraph('')  # spacing

# ============================================================
# 六、前端请求完整链路示例
# ============================================================
doc.add_heading('六、前端请求完整链路示例', level=1)

doc.add_paragraph('以用户登录为例，展示一次完整的前后端交互过程：')

add_table_with_header(
    ['步骤', '发生位置', '说明'],
    [
        ['① 用户操作', 'Login.vue', '用户填写用户名和密码，点击"登录"按钮，提交表单触发 handleLogin 方法'],
        ['② 调用Vuex', 'store/auth.js', 'Login.vue 调用 this.$store.dispatch("auth/login", form)，触发 Vuex action'],
        ['③ 发起HTTP请求', 'Axios + request.js', 'auth.js 中执行 await request.get("/users", { params: { username } })'],
        ['④ 代理转发', 'vue.config.js', '请求路径为 localhost:3000/api/users?username=alice，代理拦截 /api/* 并转发到 localhost:3001'],
        ['⑤ JSON Server处理', 'json-server', '接收到 GET /users?username=alice，从 db.json 的 users 数组查询匹配数据'],
        ['⑥ 返回数据', 'json-server', '返回匹配的用户 JSON 数组（HTTP 200）'],
        ['⑦ 响应拦截器', 'request.js', 'Axios 响应拦截器执行 response => response.data，剥去 Axios 外层包装'],
        ['⑧ 密码比对', 'store/auth.js', 'Vuex action 拿到用户数组，比对 user.password === password'],
        ['⑨ 保存登录态', 'store/auth.js', '比对成功 → commit("SET_USER", user) 存入 Vuex 状态 + sessionStorage 持久化'],
        ['⑩ 界面跳转', 'Login.vue', '登录成功 → 调用 this.$router.push("/") 跳转到首页'],
    ]
)

doc.add_paragraph('')
doc.add_paragraph('此链路同样适用于其他 API 操作（发布动态、点赞、评论等），核心流程一致。')

# ============================================================
# 七、数据字段说明
# ============================================================
doc.add_heading('七、数据字段说明', level=1)

doc.add_heading('7.1 用户（users）', level=2)
add_table_with_header(
    ['字段名', '类型', '必填', '说明'],
    [
        ['id', 'string', '自动', '自增唯一标识（JSON Server 自动生成）'],
        ['username', 'string', '是', '用户名，唯一不可重复'],
        ['email', 'string', '是', '邮箱，唯一不可重复'],
        ['password', 'string', '是', '登录密码（明文存储，演示用）'],
        ['nickname', 'string', '否', '用户昵称，默认为用户名'],
        ['avatar', 'string', '否', '头像图片URL'],
        ['bio', 'string', '否', '个人简介'],
        ['gender', 'string', '否', '性别：male / female'],
        ['birthday', 'string', '否', '生日，格式 YYYY-MM-DD'],
        ['createdAt', 'number', '是', '注册时间戳（毫秒）'],
    ]
)

doc.add_heading('7.2 动态（posts）', level=2)
add_table_with_header(
    ['字段名', '类型', '必填', '说明'],
    [
        ['id', 'string', '自动', '自增唯一标识'],
        ['userId', 'string/number', '是', '发布用户的ID，关联 users'],
        ['content', 'string', '是', '动态文字内容'],
        ['image', 'string', '否', '配图URL，不传则无图片'],
        ['createdAt', 'number', '是', '发布时间戳（毫秒）'],
    ]
)

doc.add_heading('7.3 评论（comments）', level=2)
add_table_with_header(
    ['字段名', '类型', '必填', '说明'],
    [
        ['id', 'string', '自动', '自增唯一标识'],
        ['postId', 'string/number', '是', '所属动态ID，关联 posts'],
        ['userId', 'string/number', '是', '评论用户ID，关联 users'],
        ['content', 'string', '是', '评论文字内容'],
        ['createdAt', 'number', '是', '评论时间戳（毫秒）'],
    ]
)

doc.add_heading('7.4 点赞（likes）', level=2)
add_table_with_header(
    ['字段名', '类型', '必填', '说明'],
    [
        ['id', 'string', '自动', '自增唯一标识'],
        ['postId', 'string/number', '是', '被点赞动态ID，关联 posts'],
        ['userId', 'string/number', '是', '点赞用户ID，关联 users'],
        ['createdAt', 'number', '是', '点赞时间戳（毫秒）'],
    ]
)

doc.add_heading('7.5 好友关系（friendships）', level=2)
add_table_with_header(
    ['字段名', '类型', '必填', '说明'],
    [
        ['id', 'string', '自动', '自增唯一标识'],
        ['fromUserId', 'string/number', '是', '请求发起方用户ID'],
        ['toUserId', 'string/number', '是', '请求接收方用户ID'],
        ['status', 'string', '是', '状态：pending（待处理）/ confirmed（已接受）'],
        ['createdAt', 'number', '是', '请求发送时间戳（毫秒）'],
    ]
)

doc.add_heading('7.6 通知（notifications）', level=2)
add_table_with_header(
    ['字段名', '类型', '必填', '说明'],
    [
        ['id', 'string', '自动', '自增唯一标识'],
        ['userId', 'string/number', '是', '通知接收方用户ID，关联 users'],
        ['type', 'string', '是', '通知类型：like / comment / friend_request'],
        ['fromUserId', 'string/number', '是', '触发通知的用户ID'],
        ['fromUsername', 'string', '是', '触发用户的用户名（前端直接展示用）'],
        ['postId', 'string/number', '否', '关联的动态ID（点赞/评论通知用）'],
        ['commentText', 'string/null', '否', '评论内容（评论通知时附带）'],
        ['read', 'boolean', '是', '是否已读，默认 false'],
        ['createdAt', 'number', '是', '通知时间戳（毫秒）'],
    ]
)

doc.add_heading('7.7 消息（messages）', level=2)
add_table_with_header(
    ['字段名', '类型', '必填', '说明'],
    [
        ['id', 'string', '自动', '自增唯一标识'],
        ['senderId', 'string/number', '是', '发送方用户ID，关联 users'],
        ['receiverId', 'string/number', '是', '接收方用户ID，关联 users'],
        ['content', 'string', '是', '消息文字内容'],
        ['createdAt', 'number', '是', '发送时间戳（毫秒）'],
    ]
)

# ============================================================
# 保存
# ============================================================
output_path = os.path.join(os.path.dirname(__file__), 'SocialNet_后端API接口说明.docx')
doc.save(output_path)
print(f'OK: 文档已生成: {output_path}')
