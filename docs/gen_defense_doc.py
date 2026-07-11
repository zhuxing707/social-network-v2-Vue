#!/usr/bin/env python3
"""生成 SocialNet 答辩说明文档（Word 格式）"""

from docx import Document
from docx.shared import Pt, Inches, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
import os

doc = Document()

# ── 全局样式 ──
style = doc.styles['Normal']
style.font.name = '微软雅黑'
style.font.size = Pt(11)
style.paragraph_format.line_spacing = 1.35
style.paragraph_format.space_after = Pt(4)
# 设置中文字体
style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

for i in range(1, 5):
    hs = doc.styles[f'Heading {i}']
    hs.font.name = '微软雅黑'
    hs.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    hs.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

# ── 封面 ──
for _ in range(4):
    doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('SocialNet 社交网络平台\n答辩说明文档')
run.font.size = Pt(24)
run.font.bold = True
run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = sub.add_run('—— 基于 Vue 3 的社交网络平台设计与实现')
run.font.size = Pt(14)
run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

for _ in range(3):
    doc.add_paragraph()

info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run('课程大作业 · 答辩准备材料')
run.font.size = Pt(12)
run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

doc.add_page_break()

# ── 目录页 ──
doc.add_heading('目录', level=1)
toc_items = [
    '一、项目概述',
    '二、技术栈选择理由',
    '三、项目架构解析',
    '四、核心功能与数据流详解',
    '五、路由系统详解',
    '六、Vuex 状态管理详解',
    '七、Axios 网络请求与拦截器',
    '八、Element Plus 组件使用清单',
    '九、RESTful API 设计',
    '十、关键技术点深度分析',
    '十一、可能被问到的问题及回答',
    '十二、演示流程建议',
]
for item in toc_items:
    p = doc.add_paragraph(item)
    p.paragraph_format.space_after = Pt(2)

doc.add_page_break()

# ── 一、项目概述 ──
doc.add_heading('一、项目概述', level=1)
doc.add_heading('1.1 项目背景', level=2)
doc.add_paragraph(
    'SocialNet 是一个基于 Vue.js 生态构建的单页社交网络前端应用（SPA），'
    '作为 Web 前端开发课程的综合性大作业。项目采用前后端分离架构，'
    '前端使用 Vue 3 + Vue CLI + Vue Router + Vuex + Axios + Element Plus，'
    '后端使用 JSON Server 提供 RESTful 模拟 API。'
)

doc.add_heading('1.2 项目基本信息', level=2)
table = doc.add_table(rows=8, cols=2, style='Light Shading Accent 1')
table.alignment = WD_TABLE_ALIGNMENT.CENTER
data = [
    ('项目名称', 'SocialNet 社交网络平台'),
    ('课题题目', 'Vue.js 在社交网络平台中的应用'),
    ('技术栈', 'Vue 3 + Vue CLI 5 + Vue Router 4 + Vuex 4 + Axios + Element Plus'),
    ('后端', 'JSON Server（RESTful 模拟 API，端口 3001）'),
    ('前端端口', '3000（开发服务器通过代理转发 /api 请求）'),
    ('运行方式', '需同时启动 npm run api + npm run serve'),
    ('演示账号', 'alice / bob / charlie | 密码均为 123456'),
    ('页面数量', '13 条路由，3 个带参数路由，总计 11 个功能页面 + 1 个404重定向'),
]
for i, (k, v) in enumerate(data):
    table.rows[i].cells[0].text = k
    table.rows[i].cells[1].text = v

doc.add_heading('1.3 实现功能一览', level=2)
funcs = [
    '用户注册与登录——支持用户名/邮箱登录，密码验证',
    '个人主页编辑——修改昵称、头像（Base64）、个人简介、性别、生日',
    '好友管理系统——搜索用户、发送/接受/拒绝好友请求、删除好友',
    '动态发布（文字+图片）——支持选择 JPG/PNG/GIF/WebP 图片',
    '动态点赞与取消——按钮切换心形状态，实时更新',
    '动态评论——输入框+Enter发送，关联到具体动态',
    '通知消息列表——点赞、评论、好友请求均生成通知，支持标记已读/全部已读/清除',
    '导航守卫——未登录自动跳转登录页，已登录访问登录页自动跳回首页',
    '用户搜索（防抖）——输入后 300ms 自动搜索，展示好友状态',
    '响应式单页应用（SPA）——全局导航栏 + 路由切换无刷新',
]
for f in funcs:
    doc.add_paragraph(f, style='List Bullet')

# ── 二、技术栈选择理由 ──
doc.add_heading('二、技术栈选择理由', level=1)

tech_reasons = [
    ('Vue 3', [
        '采用 Options API（相对稳定，适合初学者），数据驱动视图',
        '响应式系统（reactive / ref）让 UI 自动随数据变化更新',
        '组件化开发模式，提高代码复用性（PostCard、NavBar、ImageUploader）',
    ]),
    ('Vue CLI 5（脚手架）', [
        '零配置快速搭建项目骨架，内置 webpack、Babel、ESLint 配置',
        '开发服务器热重载（HMR），修改代码即生效',
        '支持代理配置（vue.config.js 中配置 /api 代理）',
    ]),
    ('Vue Router 4', [
        'SPA 的路由管理：13 条路由，支持嵌套路由、动态路由参数',
        '导航守卫（beforeEach）实现登录鉴权',
        '懒加载（动态 import）减少首屏加载体积',
    ]),
    ('Vuex 4', [
        '集中式状态管理，5 个模块拆分业务逻辑',
        '组件间共享数据无需层层 props 传递',
        'getters 提供派生状态（如 isLoggedIn、unreadCount）',
    ]),
    ('Axios', [
        '基于 Promise 的 HTTP 客户端，支持请求/响应拦截器',
        '拦截器统一处理 Token 注入和错误处理',
        '配合 JSON Server 完成 RESTful API 调用',
    ]),
    ('Element Plus', [
        'Vue 3 官方适配的 UI 组件库，17+ 种组件开箱即用',
        '设计统一、文档齐全，大幅减少手写样式工作量',
    ]),
    ('JSON Server', [
        '基于 JSON 文件的零配置 REST API 服务器',
        '支持标准 CRUD（GET/POST/PATCH/DELETE）',
        '适合前端开发阶段的后端模拟',
    ]),
]

for tech, reasons in tech_reasons:
    doc.add_heading(tech, level=2)
    for r in reasons:
        doc.add_paragraph(r, style='List Bullet')

# ── 三、项目架构 ──
doc.add_heading('三、项目架构解析', level=1)

doc.add_heading('3.1 目录结构', level=2)
p = doc.add_paragraph()
run = p.add_run(
    'social-network-v2/\n'
    '├── public/               # 静态资源\n'
    '├── src/\n'
    '│   ├── main.js           # 入口：挂载 Vuex + Router + Element Plus\n'
    '│   ├── App.vue           # 根组件：导航守卫 + 路由视图\n'
    '│   ├── router/index.js   # 13条路由 + 导航守卫\n'
    '│   ├── store/\n'
    '│   │   ├── index.js      # Vuex 根\n'
    '│   │   ├── auth.js       # 认证模块（登录/注册/登出/修改资料）\n'
    '│   │   ├── posts.js      # 动态模块（发布/删除/点赞/评论）\n'
    '│   │   ├── friends.js    # 好友模块（搜索/请求/接受/拒绝/删除）\n'
    '│   │   ├── notifications.js  # 通知模块\n'
    '│   │   └── users.js      # 用户模块\n'
    '│   ├── utils/request.js  # Axios 实例 + 拦截器\n'
    '│   ├── views/            # 12个视图页面\n'
    '│   └── components/       # 3个可复用组件\n'
    '├── db.json               # JSON Server 数据文件\n'
    '├── vue.config.js         # CLI配置 + 代理\n'
    '└── package.json          # 依赖管理\n'
)
run.font.size = Pt(9)
run.font.name = 'Consolas'

doc.add_heading('3.2 架构分层', level=2)

arch_data = [
    ('表现层（Views）', '12 个 Vue 单文件组件，负责 UI 渲染和用户交互'),
    ('组件层（Components）', 'NavBar（导航栏）、PostCard（动态卡片）、ImageUploader（图片上传器）'),
    ('状态管理层（Store）', '5 个 Vuex 模块，统一管理认证、动态、好友、通知、用户数据'),
    ('路由层（Router）', 'Vue Router 4，13 条路由 + 导航守卫鉴权'),
    ('网络层（Utils）', 'Axios 实例封装，请求/响应拦截器统一处理 Token'),
    ('后端层（API）', 'JSON Server，7 个 RESTful 数据端点'),
]
for name, desc in arch_data:
    p = doc.add_paragraph()
    run = p.add_run(f'{name}：')
    run.bold = True
    p.add_run(desc)

doc.add_heading('3.3 数据流架构', level=2)
doc.add_paragraph(
    '用户操作 → Vue Component（View）→ dispatch action → Vuex Action（异步 API 调用）→ '
    'Axios 实例 → JSON Server API → 返回数据 → 提交 mutation → 更新 state → '
    '响应式驱动 UI 重新渲染\n\n'
    '简单来说：组件只负责"dispatch"和"显示"，Vuex 负责"取数据+更新"，'
    'Axios 负责"发请求"，后端只管"存数据"。各层各司其职。'
)

# ── 四、核心功能与数据流 ──
doc.add_heading('四、核心功能与数据流详解', level=1)

# 4.1 用户认证
doc.add_heading('4.1 用户认证（登录/注册/鉴权）', level=2)
p = doc.add_paragraph()
p.add_run('登录流程：').bold = True
doc.add_paragraph(
    '1. 用户在 Login.vue 输入用户名/邮箱 + 密码\n'
    '2. dispatch("auth/login") 触发 Vuex action\n'
    '3. action 内先 try 按 username 查询 /users API\n'
    '4. 没找到则按 email 再查一次\n'
    '5. 找到用户后比对 password 字段\n'
    '6. 匹配成功 → 删除 password 字段，生成 mock token，commit SET_USER\n'
    '7. 同步存入 sessionStorage（刷新页面不丢登录态）\n'
    '8. 页面 initAuth 时从 sessionStorage 恢复用户状态',
    style='List Bullet'
)

p = doc.add_paragraph()
p.add_run('注册流程：').bold = True
doc.add_paragraph(
    '1. 用户填写用户名、邮箱、昵称、密码、确认密码\n'
    '2. Vue 层做前端校验（用户名≥3字符、密码≥6字符、两次输入一致）\n'
    '3. dispatch("auth/register") → 先查用户名和邮箱是否已存在\n'
    '4. 都可用 → POST /users 创建新用户\n'
    '5. 自动登录（立即设置用户状态）',
    style='List Bullet'
)

p = doc.add_paragraph()
p.add_run('导航守卫鉴权：').bold = True
doc.add_paragraph(
    '在 router.beforeEach 中：\n'
    '· 如果路由 meta.requiresAuth=true 且未登录 → 跳转到 /login\n'
    '· 如果路由 meta.guest=true（登录/注册页）且已登录 → 跳转到 /home\n'
    '· meta 元信息灵活控制每个页面的访问权限',
    style='List Bullet'
)

# 4.2 动态流
doc.add_heading('4.2 首页动态流（信息流推荐）', level=2)
doc.add_paragraph(
    '核心逻辑在 posts 模块的 loadFeed action 中：\n\n'
    '1. 一次性并行获取所有用户、好友关系、动态、点赞、评论（Promise.all，5 个请求并发）\n'
    '2. 从 friendships 中筛选出 status="confirmed" 的好友 ID\n'
    '3. 可见范围 = 自己 + 所有好友的动态（visibleIds）\n'
    '4. 对每条动态关联用户名、头像、点赞用户 ID 列表、评论列表\n'
    '5. 按 createdAt 降序排列（最新的在最上面）\n'
    '6. 前端渲染成 PostCard 列表\n\n'
    '这种"批量加载 + 前端过滤"的方式，对小规模数据更高效，避免来回串行请求。'
    '缺点是数据量大时效率低——这正是老师可能会问优化方案的地方。'
)

# 4.3 好友管理
doc.add_heading('4.3 好友管理系统', level=2)
doc.add_paragraph(
    'friendships 表设计：每个好友关系记录包含 fromUserId（发起者）、toUserId（接收者）、status（pending/confirmed）\n\n'
    '状态机流转：'
)
doc.add_paragraph('用户A向B发送请求 → friendships插入{fromUserId:A, toUserId:B, status:"pending"}', style='List Bullet')
doc.add_paragraph('B接受请求 → PATCH status 改为 "confirmed"', style='List Bullet')
doc.add_paragraph('B拒绝请求 → DELETE 该 friendship 记录', style='List Bullet')
doc.add_paragraph('任意一方删除好友 → 查询该关系记录并 DELETE', style='List Bullet')
doc.add_paragraph('搜索用户防抖：输入后 300ms 延迟搜索，避免频繁请求', style='List Bullet')
doc.add_paragraph('getFriendshipStatus 工具函数：根据查询结果返回 none/sent/pending/friends/self', style='List Bullet')

# 4.4 点赞评论
doc.add_heading('4.4 动态点赞与评论', level=2)
p = doc.add_paragraph()
p.add_run('点赞：').bold = True
doc.add_paragraph(
    '1. toggleLike action 先查是否已点赞（GET /likes?postId=x&userId=y）\n'
    '2. 已点赞 → DELETE 取消；未点赞 → POST 新增点赞记录\n'
    '3. 如果是给别人点赞 → 自动创建一条 type=like 的通知\n'
    '4. 重新获取该动态的所有点赞 ID 列表 → update likes state',
    style='List Bullet'
)
p = doc.add_paragraph()
p.add_run('评论：').bold = True
doc.add_paragraph(
    '1. addComment action → POST /comments 写入评论\n'
    '2. 立即 commit ADD_COMMENT 更新本地 state（不用等刷新）\n'
    '3. 如果是别人动态 → 自动创建 type=comment 通知',
    style='List Bullet'
)

# 4.5 通知
doc.add_heading('4.5 通知系统', level=2)
doc.add_paragraph(
    '通知类型：like（点赞）、comment（评论）、friend_request（好友请求）、friend_accepted（好友接受）\n\n'
    '核心功能：\n'
    '· 导航栏 el-badge 显示未读数（unreadCount getter）\n'
    '· 点击通知卡片标记为已读（点击 → markRead）\n'
    '· "全部已读"按钮批量标记\n'
    '· "清除全部"按钮删除所有通知\n'
    '· 未读通知左侧有蓝色小圆点指示器',
    style='List Bullet'
)

# ── 五、路由 ──
doc.add_heading('五、路由系统详解', level=1)
doc.add_paragraph('共 13 条路由（≥10 要求）+ 3 个带参数路由（≥3 要求）+ 1 个 404 重定向', style='List Bullet')
doc.add_paragraph('路由模式：HTML5 History 模式（createWebHistory），无 # 号', style='List Bullet')
doc.add_paragraph('路由懒加载：全部使用 () => import() 动态导入，按需加载', style='List Bullet')
doc.add_paragraph('meta 元信息：requiresAuth（需登录）/ guest（仅游客）控制访问权限', style='List Bullet')

route_table = doc.add_table(rows=14, cols=4, style='Light Shading Accent 1')
route_data = [
    ('路径', '名称', '类型', '说明'),
    ('/', 'Home', '普通', '首页动态流'),
    ('/login', 'Login', '游客', '登录页'),
    ('/register', 'Register', '游客', '注册页'),
    ('/profile', 'Profile', '需登录', '个人主页编辑'),
    ('/user/:userId', 'UserDetail', '需登录/参', '用户详情页（带参）'),
    ('/post/:postId', 'PostDetail', '需登录/参', '动态详情页（带参）'),
    ('/friends', 'Friends', '需登录', '好友管理'),
    ('/notifications', 'Notifications', '需登录', '通知列表'),
    ('/search?q=', 'Search', '需登录/参', '用户搜索（带参）'),
    ('/settings', 'Settings', '需登录', '账号设置'),
    ('/about', 'About', '公开', '关于页面'),
    ('/messages', 'Messages', '需登录', '消息（预留）'),
    ('/:pathMatch(.*)*', 'NotFound', '—', '404 重定向首页'),
]
for i, row_data in enumerate(route_data):
    for j, cell_text in enumerate(row_data):
        route_table.rows[i].cells[j].text = cell_text

# ── 六、Vuex ──
doc.add_heading('六、Vuex 状态管理详解', level=1)

store_desc = [
    ('auth（认证模块）', [
        'state: user（当前用户对象）、loginLoading、registerLoading、error',
        'getters: isLoggedIn、userId、username、displayName',
        'actions: login、register、logout、updateProfile、initAuth',
    ]),
    ('posts（动态模块）', [
        'state: posts（所有动态）、currentPost（当前查看的详情）、loading、error',
        'getters: feedPosts（按时间排序后的动态列表）',
        'actions: loadFeed（加载首页动态流）、loadPost（加载单条详情）、publishPost、deletePost、toggleLike、addComment',
    ]),
    ('friends（好友模块）', [
        'state: friendList、pendingRequests、sentRequests、searchResults、loading',
        'getters: 无自定义getter',
        'actions: loadAll（加载好友数据）、search（搜索）、sendRequest、acceptRequest、rejectRequest、remove、cancelRequest',
    ]),
    ('notifications（通知模块）', [
        'state: items（通知列表）、loading',
        'getters: unreadCount（未读通知数）',
        'actions: load、markRead、markAllRead、clearAll',
    ]),
    ('users（用户查询模块）', [
        'state: userProfile（查看的用户资料）、loading',
        'actions: loadUserProfile（加载指定用户）、searchUsers（搜索）',
    ]),
]

for name, items in store_desc:
    doc.add_heading(name, level=2)
    for item in items:
        doc.add_paragraph(item, style='List Bullet')

p = doc.add_paragraph()
p.add_run('Vuex 模块拆分的好处：').bold = True
doc.add_paragraph(
    '· 按业务领域划分，互不干扰\n'
    '· namespaced: true 避免不同模块的 mutation/action 命名冲突\n'
    '· 模块内通过 rootState 访问其他模块（如 posts action 中读取 auth.user）\n'
    '· 组件通过 mapState / this.$store 精准获取所需数据',
    style='List Bullet'
)

# ── 七、Axios ──
doc.add_heading('七、Axios 网络请求与拦截器', level=1)
doc.add_paragraph(
    'utils/request.js 中封装了一个 Axios 实例：\n\n'
    '· baseURL: "/api" — 所有请求自动加 /api 前缀\n'
    '· timeout: 10000ms — 请求超时 10 秒\n'
    '· 请求拦截器：从 sessionStorage 读取用户 token（mock），自动注入 Authorization 头\n'
    '· 响应拦截器：直接返回 response.data，简化数据获取\n'
    '· 代理配置：vue.config.js 将 /api 请求转发到 http://localhost:3001\n\n'
    '拦截器的意义：\n'
    '· 统一处理认证信息，每个请求不用手动添加 token\n'
    '· 统一错误处理，可扩展为全局网络错误提示\n'
    '· 组件中只需 request.get / request.post，无需关心底层细节',
    style='List Bullet'
)

# ── 八、Element Plus ──
doc.add_heading('八、Element Plus 组件使用清单', level=1)
doc.add_paragraph('全局注册了所有 Element Plus Icons，按需使用。实际使用的组件：', style='List Bullet')

ep_table = doc.add_table(rows=18, cols=2, style='Light Shading Accent 1')
ep_data = [
    ('组件名', '使用场景'),
    ('el-button', '所有操作按钮（登录、注册、发布、点赞、评论、删除等）'),
    ('el-card', '所有页面卡片容器（登录框、动态卡片、好友卡片等）'),
    ('el-input', '登录/注册输入框、搜索框、评论输入框'),
    ('el-form / el-form-item', '登录表单、注册表单、编辑资料表单'),
    ('el-tabs / el-tab-pane', '好友页面的三选项卡切换'),
    ('el-badge', '导航栏通知未读数角标'),
    ('el-avatar', '用户头像（所有页面）'),
    ('el-tag', '好友状态标签、通知类型标签'),
    ('el-empty', '空状态提示（无动态、无好友、无通知、无搜索结果）'),
    ('el-skeleton', '加载中的骨架屏（动态流、用户详情等）'),
    ('el-menu / el-menu-item', '全局导航栏（5 个菜单项）'),
    ('el-select / el-option', '编辑资料中的性别下拉选择'),
    ('el-date-picker', '编辑资料中的生日日期选择'),
    ('el-image', '动态中的图片展示'),
    ('el-alert', '错误提示、成功提示、信息提示'),
    ('el-divider', '分割线（详情页内容与评论之间）'),
    ('el-popconfirm', '删除动态/删除好友前的二次确认弹窗'),
]
for i, (c, s) in enumerate(ep_data):
    ep_table.rows[i].cells[0].text = c
    ep_table.rows[i].cells[1].text = s

# ── 九、API ──
doc.add_heading('九、RESTful API 设计', level=1)
doc.add_paragraph(
    '后端使用 JSON Server 提供 7 个数据端点。符合 REST 设计规范，每个端点支持标准 CRUD：'
)

api_table = doc.add_table(rows=8, cols=3, style='Light Shading Accent 1')
api_data = [
    ('端点', 'CRUD', '说明'),
    ('/users', 'GET/POST/PATCH/DELETE', '用户注册、登录、资料管理'),
    ('/posts', 'GET/POST/DELETE', '动态的发布、删除、获取'),
    ('/comments', 'GET/POST/DELETE', '动态评论的增删查'),
    ('/likes', 'GET/POST/DELETE', '点赞/取消点赞'),
    ('/friendships', 'GET/POST/PATCH/DELETE', '好友请求、接受、删除'),
    ('/notifications', 'GET/POST/PATCH/DELETE', '通知的创建、读取、清除'),
    ('/messages', 'GET/POST', '私信（预留功能）'),
]
for i, (ep, crud, desc) in enumerate(api_data):
    api_table.rows[i].cells[0].text = ep
    api_table.rows[i].cells[1].text = crud
    api_table.rows[i].cells[2].text = desc

doc.add_paragraph(
    '\n关键设计要点：\n'
    '· 查询：GET /users?username=xxx — JSON Server 支持按字段过滤\n'
    '· 新建：POST /posts 自动生成 id 和返回完整对象\n'
    '· 更新：PATCH /users/1 仅传递需要修改的字段\n'
    '· 删除：DELETE /likes/1 的同时需级联删除关联的 notifications\n'
    '· 无外键约束：JSON Server 不维护关系，前端手动关联（如 posts + likes + comments）',
    style='List Bullet'
)

# ── 十、关键技术点 ──
doc.add_heading('十、关键技术点深度分析', level=1)

tech_deep = [
    ('10.1 图片上传实现',
     'ImageUploader 组件使用 FileReader API 将图片读取为 Base64 DataURL。'
     '限制：仅 JPG/PNG/GIF/WebP 格式，最大 3MB。'
     '支持点击选择和拖拽上传（@dragover/@drop 事件）。'
     '因为是前端大作业，没有实际后端服务器，所以 Base64 存储是合理折中方案。'
     '正式生产中应使用对象存储（OSS/S3）保存图片 URL。'),
    ('10.2 响应式数据流',
     'Vue 3 的响应式系统基于 Proxy。当 Vuex state 更新时，'
     '依赖该 state 的 computed 属性自动重新计算，触发视图更新。'
     '例如修改好友列表后，computed 中 filter 的结果会自动变化。'),
    ('10.3 动态流可见范围控制',
     '仅显示自己和好友的动态。从 friendships 中筛选 status="confirmed" 的好友 ID，'
     '构建 visibleIds，然后过滤 posts。缺点是每次重新加载全量数据，'
     '可优化点：后端支持分页查询、按 friends 过滤。'),
    ('10.4 导航守卫的权限控制',
     '使用 Vue Router 的 beforeEach 钩子。关键代码：\n'
     '· if (to.meta.requiresAuth && !isLoggedIn) → next({ name: "Login" })\n'
     '· if (to.meta.guest && isLoggedIn) → next({ name: "Home" })\n'
     '· else → next()\n'
     '这种设计将鉴权逻辑集中在路由层而非每个页面，易于维护。'),
    ('10.5 多模块 Vuex 的模块间通信',
     'posts action 中通过 rootState.auth.user 读取当前用户。'
     'friends action 中调用 dispatch("loadAll") 保持 state 同步。'
     'notification 在 like/comment/friend_request 创建时自动生成。'),
    ('10.6 防抖搜索',
     '在 Friends.vue 中使用 setTimeout + clearTimeout 实现 300ms 防抖。'
     '用户连续输入时只触发最后一次搜索请求，减少 API 调用。'),
]

for title, content in tech_deep:
    doc.add_heading(title, level=2)
    doc.add_paragraph(content)

# ── 十一、Q&A ──
doc.add_heading('十一、可能被问到的问题及回答', level=1)

qa_pairs = [
    ('Q1: 为什么选择 Vue 3 而不是 React 或 Angular？',
     'A: 课程要求是 Vue.js 相关课题，选择 Vue 3 是最直接的匹配。'
     '从技术角度，Vue 3 相比 Vue 2 性能更好（Proxy 替代 defineProperty）、'
     '支持更好的 TypeScript 支持、组合式 API 更灵活。'
     '比 React 门槛低，比 Angular 轻量，适合这个规模的项目。'),
    
    ('Q2: 为什么用 Options API 而不是 Composition API？',
     'A: 对于中小型项目和初学者，Options API（data/computed/methods 分块）'
     '结构清晰、学习成本低。组合式 API 更适合复杂逻辑复用（自定义 hooks），'
     '但本项目各页面逻辑相对独立，Options API 完全够用。'),
    
    ('Q3: 你的数据是 Mock 的，如果换成真实后端需要改什么？',
     'A: 主要有三处修改：\n'
     '1. request.js 中的 baseURL 改为真实 API 地址\n'
     '2. 登录逻辑改为 JWT token 验证（不需要本地比对密码）\n'
     '3. 图片上传改为上传到 OSS/云存储获取 URL，而不是 Base64\n'
     'Vuex 中的 action 逻辑本身不需要大改，只需 API 调用方式微调。'),
    
    ('Q4: 为什么用 JSON Server 而不是真实后端？',
     'A: 本项目是前端课程的大作业，重点是前端技术的实践。'
     'JSON Server 可以零配置提供标准 RESTful API，'
     '让我们专注于前端功能实现而不被后端开发分散精力。'
     '它支持完整的 CRUD 操作，模拟数据效果接近真实 API。'),
    
    ('Q5: 动态流的数据加载方式是否有性能问题？',
     'A: 目前是一次性加载所有数据在前端过滤。'
     '数据量小（模拟数据几十条）时没有问题。'
     '如果需要优化，可以改为后端支持分页参数（_page、_limit）'
     '和按好友 ID 过滤。目前的设计是为了简化实现。'),
    
    ('Q6: 说说你遇到的最大技术难点？',
     'A: 最大的难点是多模块 Vuex 之间的数据联动。'
     '比如点赞成功后需要更新 posts 模块的 state，同时通知 notifications 模块。'
     '解决方案是充分利用 Promise.all 并行请求，'
     '以及在 action 中通过 rootState 和 commit 跨模块操作。'
     '另外，好友状态管理的"四状态转换"（none → sent → friends / pending → none）'
     '也需要仔细设计逻辑边界。'),
    
    ('Q7: 项目有没有什么可以改进的地方？',
     'A: 有几个方向：\n'
     '1. 后端接入真实数据库（MySQL/MongoDB），用 Node.js + Express 或 Spring Boot\n'
     '2. 图片使用 OSS 对象存储，不再用 Base64\n'
     '3. 添加实时消息功能（WebSocket/Socket.IO）\n'
     '4. 支持富文本编辑器和话题标签\n'
     '5. 引入单元测试（Jest/Vitest）'),
    
    ('Q8: 路由懒加载是怎么实现的？有什么好处？',
     'A: router/index.js 中所有 component 使用 () => import() 动态导入语法。'
     'Webpack 会自动将懒加载的组件拆分为单独的 chunk 文件。'
     '好处是首屏只加载必要的代码，其他页面按需加载，减少首屏加载时间。'),
    
    ('Q9: Element Plus 单独引入 vs 全局引入有什么区别？',
     'A: 本项目中使用了全局注册（app.use(ElementPlus) + 全局注册图标）。'
     '优点是开发方便、无需每个组件重复 import。'
     '缺点是打包体积略大。正式项目可以按需引入（需安装 unplugin-vue-components 插件），'
     '但作为大作业，全局引入更简洁清晰。'),
    
    ('Q10: 前端如何保证安全性？',
     'A: 目前做了几个层面的防护：\n'
     '1. 路由导航守卫防止未授权访问\n'
     '2. 删除动态时校验 userId 是否匹配（后端也应校验）\n'
     '3. 图片上传做格式和大小限制\n'
     '4. 密码不在前端以明文日志输出\n'
     '但需要注意：前端安全只是辅助，真正的安全防线在后端。'),
]

for q, a in qa_pairs:
    p = doc.add_paragraph()
    p.add_run(q).bold = True
    p2 = doc.add_paragraph()
    p2.add_run(a)
    doc.add_paragraph()  # spacing

# ── 十二、演示流程 ──
doc.add_heading('十二、演示流程建议', level=1)

demo_steps = [
    ('启动', '打开两个终端，分别运行 npm run api 和 npm run serve'),
    ('登录演示', '用 alice / 123456 登录，展示登录过程（异步 loading 按钮状态）'),
    ('首页动态流', '展示动态卡片、点赞状态、评论展开、评论区交互。可以点赞 Bob 的动态，展示通知联动'),
    ('发布动态', '展开输入框，输入文字 + 选择图片（可展示拖拽上传），点击发布。展示动态立即出现在首页顶部'),
    ('搜索用户', '搜索 "bob"，展示搜索结果和好友状态标签'),
    ('好友管理', '切换"请求"Tab，展示待处理的请求、已发送的请求，演示接受/拒绝/撤回操作'),
    ('用户详情', '点击某个用户头像查看其个人页和个人动态列表'),
    ('通知列表', '查看收到的通知，演示标记已读/全部已读/清除全部'),
    ('个人主页', '编辑昵称/简介/性别/生日，保存后展示更新'),
    ('退出登录', '点击退出按钮，验证自动跳转到登录页且无法访问其他页面'),
    ('注册新用户', '演示注册流程（可选环节）'),
]

for i, (step, desc) in enumerate(demo_steps, 1):
    p = doc.add_paragraph()
    p.add_run(f'步骤 {i} — {step}：').bold = True
    doc.add_paragraph(desc, style='List Bullet')

# ── 保存 ──
output_path = os.path.join(os.path.dirname(__file__), 'SocialNet_答辩说明文档.docx')
doc.save(output_path)
import sys
import codecs
sys.stdout = codecs.getwriter('utf-8')(sys.stdout.buffer)
print(f'文档已生成 -> {output_path}')
