#!/usr/bin/env python3
"""
SocialNet 用户说明文档 + 代码对照
每个功能都标注了对应的源码文件、函数名、行号，方便答辩时对着代码讲
"""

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
style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

for i in range(1, 5):
    hs = doc.styles[f'Heading {i}']
    hs.font.name = '微软雅黑'
    hs.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    hs.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

for section in doc.sections:
    section.top_margin = Cm(2.0)
    section.bottom_margin = Cm(2.0)
    section.left_margin = Cm(2.5)
    section.right_margin = Cm(2.5)

# ── 辅助函数 ──
def add_code_ref(desc, path, line_info=""):
    """加一个代码引用框"""
    p = doc.add_paragraph()
    run = p.add_run('📁 ' + desc)
    run.bold = True
    run.font.size = Pt(10)
    p2 = doc.add_paragraph()
    ref = '    文件路径：' + path
    if line_info:
        ref += ' ｜ ' + line_info
    run2 = p2.add_run(ref)
    run2.font.size = Pt(9)
    run2.font.color.rgb = RGBColor(0x66, 0x66, 0x66)
    p2.paragraph_format.space_after = Pt(2)

def add_code_block(label, code):
    """加一段代码块（等宽字体）"""
    p = doc.add_paragraph()
    run = p.add_run(code)
    run.font.name = 'Consolas'
    run.font.size = Pt(9)
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(6)

def add_step_table(title, headers, rows):
    """带标题的分步操作表格"""
    doc.add_heading(title, level=3)
    t = doc.add_table(rows=len(rows)+1, cols=len(headers), style='Light Grid Accent 1')
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = h
    for r, row in enumerate(rows):
        for c, val in enumerate(row):
            t.rows[r+1].cells[c].text = val
    doc.add_paragraph()
    return t


# ===================================================================
#  封 面
# ===================================================================
for _ in range(4):
    doc.add_paragraph()

title = doc.add_paragraph()
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = title.add_run('SocialNet 社交网络平台\n用户说明文档\n（附代码对照）')
run.font.size = Pt(24)
run.font.bold = True
run.font.color.rgb = RGBColor(0x1a, 0x1a, 0x2e)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = sub.add_run('每个功能点均标注对应的源码文件、函数名和核心代码行')
run.font.size = Pt(12)
run.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

doc.add_paragraph()
info = doc.add_paragraph()
info.alignment = WD_ALIGN_PARAGRAPH.CENTER
run = info.add_run('课程大作业 · 用户操作手册 · 答辩参考')
run.font.size = Pt(11)
run.font.color.rgb = RGBColor(0x99, 0x99, 0x99)

doc.add_page_break()

# ===================================================================
#  一、项目结构总览
# ===================================================================
doc.add_heading('一、项目结构总览', level=1)

doc.add_paragraph('理解源码结构是答辩时的基础。下面是 SocialNet 的完整目录树，标注了每个文件的关键职责。')

add_code_block('项目目录结构',
    'social-network-v2/\n'
    '├── vue.config.js          # 代理配置：/api→localhost:3001\n'
    '├── package.json           # 依赖管理 & npm scripts\n'
    '├── db.json                # JSON Server 数据（7个端点）\n'
    '├── public/\n'
    '└── src/\n'
    '    ├── main.js            # 入口：挂载 Vuex + Router + Element Plus\n'
    '    ├── App.vue            # 根组件：isLoggedIn ? NavBar : 隐藏\n'
    '    ├── assets/main.css    # 全局样式\n'
    '    ├── utils/\n'
    '    │   └── request.js     # ⭐ Axios 实例 + 双拦截器\n'
    '    ├── router/\n'
    '    │   └── index.js       # ⭐ 13条路由 + 导航守卫 beforeEach\n'
    '    ├── store/\n'
    '    │   ├── index.js       # Vuex 根，5个模块\n'
    '    │   ├── auth.js        # 认证模块：login / register / logout / updateProfile\n'
    '    │   ├── posts.js       # 动态模块：loadFeed / publish / toggleLike / addComment\n'
    '    │   ├── friends.js     # 好友模块：search / sendRequest / accept / reject / remove\n'
    '    │   ├── notifications.js # 通知模块：load / markRead / markAllRead / clearAll\n'
    '    │   └── users.js       # 用户模块：loadUserProfile / searchUsers\n'
    '    ├── views/             # 12个页面组件\n'
    '    │   ├── Login.vue      # 登录页\n'
    '    │   ├── Register.vue   # 注册页\n'
    '    │   ├── Home.vue       # 首页动态流 + 发布框\n'
    '    │   ├── Profile.vue    # 个人主页 + 编辑资料\n'
    '    │   ├── Friends.vue    # 好友管理（3个Tab）\n'
    '    │   ├── Notifications.vue # 通知列表\n'
    '    │   ├── PostDetail.vue # 动态详情页（完整评论区）\n'
    '    │   ├── UserDetail.vue # 用户详情页\n'
    '    │   ├── Search.vue     # 用户搜索\n'
    '    │   ├── Settings.vue   # 设置页\n'
    '    │   ├── Messages.vue   # 消息（预留）\n'
    '    │   └── About.vue      # 关于页\n'
    '    └── components/\n'
    '        ├── NavBar.vue     # 导航栏 + 通知角标\n'
    '        ├── PostCard.vue   # 动态卡片（含点赞评论）\n'
    '        └── ImageUploader.vue # 图片上传组件\n'
)

doc.add_page_break()

# ===================================================================
#  二、技术架构
# ===================================================================
doc.add_heading('二、技术架构 — 前置知识', level=1)

doc.add_heading('2.1 前后端通信链路', level=2)
doc.add_paragraph('理解"用户点击按钮 → 前端代码 → 后端 API → 数据返回"的完整链路，是答辩时的核心。')

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('完整请求链路（以登录为例）：').bold = True

link_rows = [
    ('步骤', '位置（含行号）', '代码'),
    ('① 用户点登录', ('src/views/Login.vue 第28行\n'
     '<el-form @submit.prevent="handleLogin">'), '表单提交 → handleLogin()'),
    ('② dispatch action', ('src/views/Login.vue 第52行\n'
     '→ src/store/auth.js 第24行'), ('this.$store.dispatch("auth/login", form)\n'
     'async login({ commit }, { credential, password })')),
    ('③ 发 Axios 请求', 'src/store/auth.js 第27行', 'await request.get("/users", { params: { username: credential } })'),
    ('④ baseURL=/api', 'src/utils/request.js 第4行', 'axios.create({ baseURL: "/api", timeout: 10000 })'),
    ('⑤ 代理转发', 'vue.config.js 第6-10行', ('proxy: { "/api": { target: "http://localhost:3001", '
     'pathRewrite: { "^/api": "" } } }')),
    ('⑥ JSON Server 处理', 'db.json users 数组', '按 ?username=alice 过滤 → 返回匹配的用户对象'),
    ('⑦ 响应拦截器', 'src/utils/request.js 第20行', 'response => response.data  // 剥掉Axios包装'),
    ('⑧ 密码比对', 'src/store/auth.js 第32-33行', ('if (user.password !== password) { commit("SET_ERROR", "密码错误"); '
     'return false }')),
    ('⑨ commit 更新状态', 'src/store/auth.js 第37-39行', ('commit("SET_USER", safeUser)\n'
     'sessionStorage.setItem("sn_user", JSON.stringify(safeUser))')),
    ('⑩ 视图更新', 'Vue 响应式自动', 'Vuex state 变化 → computed isLoggedIn 变化 → UI 重新渲染'),
]

lt = doc.add_table(rows=len(link_rows), cols=3, style='Light Grid Accent 1')
lt.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(link_rows):
    for c, val in enumerate(row):
        lt.rows[i].cells[c].text = val

doc.add_paragraph()

doc.add_heading('2.2 关键配置点', level=2)

p = doc.add_paragraph()
p.add_run('① vue.config.js（代理配置）').bold = True
add_code_block('vue.config.js（源码第6-12行）',
    'devServer: {\n'
    '  port: 3000,\n'
    '  proxy: {\n'
    '    "/api": {\n'
    '      target: "http://localhost:3001",  // 转发目标\n'
    '      changeOrigin: true,\n'
    '      pathRewrite: { "^/api": "" }      // 去掉/api前缀\n'
    '    }\n'
    '  }\n'
    '}'
)
doc.add_paragraph('老师问"前后端怎么连的"时，指着这段代码说：前端 3000 端口通过 proxy 把 /api 请求转发到后端 3001。')

p = doc.add_paragraph()
p.add_run('② utils/request.js（Axios 实例 + 拦截器）').bold = True
add_code_block('request.js（完整源码共23行）',
    'const service = axios.create({\n'
    '  baseURL: "/api",          // 所有请求加 /api 前缀\n'
    '  timeout: 10000            // 10秒超时\n'
    '})\n\n'
    '// 请求拦截器：每次发请求前自动注入token\n'
    'service.interceptors.request.use(config => {\n'
    '  const userStr = sessionStorage.getItem("sn_user")\n'
    '  if (userStr) {\n'
    '    const user = JSON.parse(userStr)\n'
    '    if (user && user.token) {\n'
    '      config.headers["Authorization"] = `Bearer ${user.token}`\n'
    '    }\n'
    '  }\n'
    '  return config\n'
    '})\n\n'
    '// 响应拦截器：剥掉Axios包装，只留纯净JSON\n'
    'service.interceptors.response.use(\n'
    '  response => response.data\n'
    ')'
)
doc.add_paragraph('老师问"Axios 在哪、拦截器做了什么"时，打开这个文件直接讲。')

p = doc.add_paragraph()
p.add_run('③ router/index.js（导航守卫）').bold = True
add_code_block('导航守卫（router/index.js 末尾）',
    'router.beforeEach((to, from, next) => {\n'
    '  const isLoggedIn = store.getters["auth/isLoggedIn"]\n'
    '  if (to.meta.requiresAuth && !isLoggedIn) {\n'
    '    next({ name: "Login" })       // 未登录→跳登录\n'
    '  } else if (to.meta.guest && isLoggedIn) {\n'
    '    next({ name: "Home" })        // 已登录→跳首页\n'
    '  } else {\n'
    '    next()                          // 正常放行\n'
    '  }\n'
    '})'
)
doc.add_paragraph('老师问"路由鉴权怎么做的"时，指着 beforeEach 讲清楚 meta 字段的作用。')

doc.add_page_break()

# ===================================================================
#  三、登录与注册
# ===================================================================
doc.add_heading('三、登录与注册', level=1)

doc.add_heading('3.1 登录功能', level=2)

doc.add_paragraph('点击事件链：')
add_step_table('登录操作 → 代码', ['操作/位置', '文件路径', '具体代码'],
    [
        ('用户点击"登录"按钮', 'src/views/Login.vue', '<el-form @submit.prevent="handleLogin">'),
        ('handleLogin 方法被调用', 'src/views/Login.vue', 'methods: { handleLogin() → dispatch("auth/login") }'),
        ('auth.js login action', 'src/store/auth.js', 'async login({ commit }, { credential, password })'),
        ('先按username查', 'src/store/auth.js 第27行', 'await request.get("/users", { params: { username: credential } })'),
        ('没找到按email查', 'src/store/auth.js 第29行', 'await request.get("/users", { params: { email: credential } })'),
        ('比对密码', 'src/store/auth.js 第32行', 'if (user.password !== password) → 密码错误'),
        ('匹配成功', 'src/store/auth.js 第37-39行', 'commit("SET_USER", safeUser) + sessionStorage.setItem'),
        ('跳转首页', 'Login.vue', 'if (ok) this.$router.push("/")'),
    ]
)

doc.add_paragraph('老师问"登录数据怎么验证"时：打开 store/auth.js 第25-40行，指着代码说明登录流程（三步：查用户→比密码→存状态）。')

doc.add_heading('3.2 注册功能', level=2)

add_step_table('注册操作 → 代码', ['操作/位置', '文件路径', '具体代码'],
    [
        ('用户填写表单', 'src/views/Register.vue', 'form: { username, email, nickname, password }'),
        ('前端校验', 'Register.vue', 'passwordError computed：两次密码不一致时返回警告'),
        ('dispatch register', 'Register.vue', 'this.$store.dispatch("auth/register", this.form)'),
        ('查重用户名', 'src/store/auth.js', 'await request.get("/users", { params: { username } })'),
        ('查重邮箱', 'src/store/auth.js', 'await request.get("/users", { params: { email } })'),
        ('POST创建用户', 'src/store/auth.js', 'await request.post("/users", newUser)'),
        ('自动登录', 'src/store/auth.js', '自动 commit SET_USER 并写入 sessionStorage'),
    ]
)

doc.add_paragraph('老师问"怎么防止重复注册"时：auth.js 中先查 username 再查 email，存在则返回 false + 设置 error。')

doc.add_heading('3.3 登录态恢复（页面刷新不丢登录）', level=2)
add_code_ref('App.vue created 时恢复登录态', 'src/App.vue', '第14行：this.$store.dispatch("auth/initAuth")')
add_code_ref('initAuth 从 sessionStorage 读', 'src/store/auth.js', '末尾：initAuth action')
doc.add_paragraph('登录时存 sessionStorage.setItem("sn_user", JSON.stringify(safeUser))')
doc.add_paragraph('刷新页面时 App.vue created → initAuth → sessionStorage.getItem → commit SET_USER', style='List Bullet')
doc.add_paragraph('关闭标签页 → sessionStorage 自动清除 → 需要重新登录', style='List Bullet')

doc.add_page_break()

# ===================================================================
#  四、首页动态流
# ===================================================================
doc.add_heading('四、首页动态流', level=1)

doc.add_heading('4.1 动态列表加载', level=2)
add_code_ref('Home.vue created 触发加载', 'src/views/Home.vue', '第40行：this.$store.dispatch("posts/loadFeed")')
add_code_ref('loadFeed action 核心', 'src/store/posts.js', '第38-80行')

doc.add_paragraph('loadFeed action 的完整逻辑（老师很可能问这个）：')

p = doc.add_paragraph()
p.add_run('第1步：Promise.all 并行请求5个API').bold = True
add_code_block('posts.js 第44-50行',
    'const [allUsers, allFriendships, allPosts, allLikes, allComments] = await Promise.all([\n'
    '  request.get("/users"),            // 用户信息\n'
    '  request.get("/friendships"),      // 好友关系\n'
    '  request.get("/posts"),            // 动态\n'
    '  request.get("/likes"),            // 点赞\n'
    '  request.get("/comments")          // 评论\n'
    '])'
)

p = doc.add_paragraph()
p.add_run('第2步：筛选可见范围').bold = True
add_code_block('posts.js 第52-57行',
    'const friendIds = allFriendships\n'
    '  .filter(f => f.status === "confirmed" && (f.fromUserId === user.id || f.toUserId === user.id))\n'
    '  .map(f => f.fromUserId === user.id ? f.toUserId : f.fromUserId)\n'
    'const visibleIds = [...new Set([user.id, ...friendIds])]\n'
    'const visiblePosts = allPosts.filter(p => visibleIds.includes(p.userId))'
)

p = doc.add_paragraph()
p.add_run('第3步：关联用户名、点赞、评论数据').bold = True
add_code_block('posts.js 第62-73行',
    'const enriched = visiblePosts.map(post => {\n'
    '  const u = userMap[post.userId] || {}\n'
    '  const postLikes = allLikes.filter(l => l.postId === post.id)\n'
    '  const postComments = allComments.filter(c => c.postId === post.id)\n'
    '  return {\n'
    '    ...post,\n'
    '    username: u.nickname || u.username || "未知",\n'
    '    likes: postLikes.map(l => l.userId),    // 存点赞用户ID数组\n'
    '    comments: postComments                   // 存完整评论对象数组\n'
    '  }\n'
    '})'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('第4步：feedPosts getter 按时间排序').bold = True
add_code_block('posts.js 第12-14行',
    'feedPosts: state => {\n'
    '  return [...state.posts].sort((a, b) => b.createdAt - a.createdAt)\n'
    '}'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('💡 老师追问"为什么不按需加载"时可以答：').bold = True
p.add_run('模拟数据量小，批量加载更高效。真实场景应改为后端分页（?_page=1&_limit=10）+ 按好友 ID 过滤。')

doc.add_heading('4.2 发布动态', level=2)
add_code_ref('发布按钮点击事件', 'src/views/Home.vue', '第11行：@click="submitPost"')

add_step_table('发布流程', ['步骤', '文件', '代码/说明'],
    [
        ('展开发布框', 'Home.vue', '@focus="expanded = true"，展示 ImageUploader 和发布按钮'),
        ('输入内容', 'Home.vue', 'v-model="newContent" 双向绑定'),
        ('选择图片', 'components/ImageUploader.vue', 'FileReader API 转 Base64，限制3MB'),
        ('点击发布', 'Home.vue', 'dispatch("posts/publishPost", { content, image })'),
        ('publishPost', 'src/store/posts.js', 'await request.post("/posts", {...})'),
        ('commit 更新列表', 'src/store/posts.js', 'commit("ADD_POST") → 动态立即出现在首页顶部'),
    ]
)

doc.add_heading('4.3 动态卡片结构', level=2)
add_code_ref('PostCard.vue 完整组件', 'src/components/PostCard.vue', '共90行')
doc.add_paragraph('PostCard 接收 prop `post`，在 template 中渲染：')
doc.add_paragraph('头部：头像 + 用户名（router-link 跳转 /user/:userId）+ 时间 + 删除按钮（仅作者）', style='List Bullet')
doc.add_paragraph('内容：文字（white-space:pre-wrap 保留换行）+ el-image 展示图片', style='List Bullet')
doc.add_paragraph('统计：❤️ 赞数 + 💬 评论数', style='List Bullet')
doc.add_paragraph('操作栏：🤍/❤️ 赞按钮 + 💬 评论展开按钮 + 🔗 详情链接', style='List Bullet')

doc.add_page_break()

# ===================================================================
#  五、评论功能 — 代码对照
# ===================================================================
doc.add_heading('五、【关键功能】评论功能 - 代码对照', level=1)

doc.add_paragraph('评论功能在两个地方实现：PostCard（首页卡片）和 PostDetail（详情页），但核心逻辑相同。')

doc.add_heading('5.1 评论的 UI 交互', level=2)

# PostCard 评论
doc.add_heading('场景一：首页卡片展开评论', level=3)
add_code_ref('PostCard - 评论按钮点击事件', 'src/components/PostCard.vue', '第21行：@click="toggleComments"')
add_code_ref('comments section 展开逻辑', 'src/components/PostCard.vue', '第24行：v-if="showComments" → transition name="fade-slide"')

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('核心模板代码：').bold = True
add_code_block('PostCard.vue — 评论区模板',
    '<!-- 评论展开按钮 -->\n'
    '<el-button text class="action-btn" @click="toggleComments">\n'
    '  💬 评论\n'
    '</el-button>\n\n'
    '<!-- 评论区（v-if + transition 控制显隐） -->\n'
    '<transition name="fade-slide">\n'
    '  <div v-if="showComments" class="comment-section">\n'
    '    <!-- 评论列表 -->\n'
    '    <div v-for="c in post.comments" :key="c.id">\n'
    '      <el-avatar :size="28">{{ c.username?.charAt(0)?.toUpperCase() }}</el-avatar>\n'
    '      <span style="font-weight:600;">{{ c.username }}</span>\n'
    '      <span>{{ c.content }}</span>\n'
    '      <div>{{ formatTime(c.createdAt) }}</div>\n'
    '    </div>\n'
    '    <!-- 评论输入框 -->\n'
    '    <el-input v-model="newComment" placeholder="写评论..." @keyup.enter="submitComment" />\n'
    '    <el-button type="primary" :disabled="!newComment.trim()" @click="submitComment">\n'
    '      发送\n'
    '    </el-button>\n'
    '  </div>\n'
    '</transition>'
)

# PostDetail 评论
doc.add_heading('场景二：详情页评论区（完整版）', level=3)
add_code_ref('PostDetail 详情页评论区', 'src/views/PostDetail.vue', '第42-63行')
doc.add_paragraph('与 PostCard 的区别：评论区在独立的 el-card 中，展示空间更大，始终可见不需要点击展开。')

doc.add_heading('5.2 评论提交的核心逻辑', level=2)
add_code_ref('submitComment 方法', 'src/components/PostCard.vue', '第74-78行')

add_code_block('PostCard.vue — submitComment 方法',
    'async submitComment() {\n'
    '  if (!this.newComment.trim()) return\n'
    '  await this.$store.dispatch("posts/addComment", {\n'
    '    postId: this.post.id,\n'
    '    content: this.newComment\n'
    '  })\n'
    '  this.newComment = ""    // 清空输入框\n'
    '}'
)

doc.add_heading('5.3 Vuex addComment action（完整数据流）', level=2)
add_code_ref('addComment 核心实现', 'src/store/posts.js', '第157-171行')

add_code_block('posts.js — addComment action',
    'async addComment({ commit, rootState }, { postId, content }) {\n'
    '  const user = rootState.auth.user\n'
    '  if (!user || !content.trim()) return\n'
    '  try {\n'
    '    // ① POST 评论到后端\n'
    '    const res = await request.post("/comments", {\n'
    '      postId, userId: user.id, content: content.trim(), createdAt: Date.now()\n'
    '    })\n'
    '    \n'
    '    // ② 立即更新本地 state（无需刷新页面）\n'
    '    commit("ADD_COMMENT", {\n'
    '      postId,\n'
    '      comment: { ...res, username: user.nickname || user.username }\n'
    '    })\n'
    '    \n'
    '    // ③ 如果是别人动态 → 自动创建通知\n'
    '    const post = await request.get(`/posts/${postId}`)\n'
    '    if (post.userId !== user.id) {\n'
    '      await request.post("/notifications", {\n'
    '        userId: post.userId, type: "comment",\n'
    '        fromUserId: user.id, fromUsername: user.nickname || user.username,\n'
    '        postId, commentText: content.trim(), read: false, createdAt: Date.now()\n'
    '      })\n'
    '    }\n'
    '  } catch (e) {}\n'
    '}'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('💡 答辩重点：').bold = True
p.add_run('addComment 是"前端即时更新 + 后端持久化"的典型例子。'
          'commit("ADD_COMMENT") 让用户输入的文字立刻出现在评论区，'
          '而 POST /comments 同时保存到后端（db.json）。'
          '这条 action 还自动判断是否给别人评论，是的话生成通知——'
          '老师问"跨模块联动"时这就是最佳案例。')

doc.add_heading('5.4 ADD_COMMENT mutation', level=2)
add_code_ref('ADD_COMMENT mutation', 'src/store/posts.js', '第26-33行')
add_code_block('posts.js — ADD_COMMENT mutation',
    'ADD_COMMENT(state, { postId, comment }) {\n'
    '  // 更新 posts 数组中的评论\n'
    '  const p = state.posts.find(x => x.id === postId)\n'
    '  if (p) { if (!p.comments) p.comments = []; p.comments.push(comment) }\n'
    '  // 也更新 currentPost（详情页）\n'
    '  if (state.currentPost && state.currentPost.id === postId) {\n'
    '    if (!state.currentPost.comments) state.currentPost.comments = []\n'
    '    state.currentPost.comments.push(comment)\n'
    '  }\n'
    '}'
)
doc.add_paragraph('同时更新 posts[] 和 currentPost，确保首页卡片和详情页的评论数据一致。')

doc.add_page_break()

# ===================================================================
#  六、点赞功能 — 代码对照
# ===================================================================
doc.add_heading('六、【关键功能】点赞功能 - 代码对照', level=1)

doc.add_heading('6.1 UI 交互', level=2)
add_code_ref('PostCard - 点赞按钮', 'src/components/PostCard.vue', '第8-9行')
add_code_block('PostCard.vue — 点赞按钮模板',
    '<el-button :type="isLiked ? \'danger\' : \'default\'" text class="action-btn" @click="onLike">\n'
    '  {{ isLiked ? \'❤️\' : \'🤍\' }} 赞\n'
    '</el-button>'
)

doc.add_paragraph('关键点：:type 动态绑定 + 三元表达式控制心形图标，同一个按钮覆盖点赞和取消点赞两种状态。')

doc.add_heading('6.2 点赞状态计算', level=2)
add_code_ref('PostCard - isLiked / likeCount computed', 'src/components/PostCard.vue', '第58-60行')
add_code_block('PostCard.vue — computed 属性',
    'isLiked() { return this.post?.likes?.includes(this.$store.getters["auth/userId"]) },\n'
    'likeCount() { return this.post?.likes?.length || 0 }'
)
doc.add_paragraph('通过 post.likes 数组是否包含当前用户 ID 判断是否已点赞，数组长度就是点赞数，纯前端计算不需要额外请求。')

doc.add_heading('6.3 toggleLike action', level=2)
add_code_ref('toggleLike 核心实现', 'src/store/posts.js', '第136-156行')

add_code_block('posts.js — toggleLike action（完整）',
    'async toggleLike({ commit, rootState }, postId) {\n'
    '  const user = rootState.auth.user\n'
    '  if (!user) return\n'
    '  try {\n'
    '    // ① 查是否已点赞\n'
    '    const existing = await request.get("/likes", { params: { postId, userId: user.id } })\n'
    '    \n'
    '    if (existing.length > 0) {\n'
    '      // ② 已点赞 → 删除（取消点赞）\n'
    '      await request.delete(`/likes/${existing[0].id}`)\n'
    '    } else {\n'
    '      // ③ 未点赞 → 新增\n'
    '      await request.post("/likes", { postId, userId: user.id, createdAt: Date.now() })\n'
    '      // ④ 给别人点赞 → 生成通知\n'
    '      const post = await request.get(`/posts/${postId}`)\n'
    '      if (post.userId !== user.id) {\n'
    '        await request.post("/notifications", {\n'
    '          userId: post.userId, type: "like",\n'
    '          fromUserId: user.id, fromUsername: user.nickname || user.username,\n'
    '          postId, commentText: null, read: false, createdAt: Date.now()\n'
    '        })\n'
    '      }\n'
    '    }\n'
    '    // ⑤ 重新获取点赞列表，更新 state\n'
    '    const updatedLikes = await request.get("/likes", { params: { postId } })\n'
    '    commit("UPDATE_POST_LIKES", { postId, likes: updatedLikes.map(l => l.userId) })\n'
    '  } catch (e) {}\n'
    '}'
)

doc.add_paragraph('👆 老师问"点赞怎么实现的"时打开 posts.js 第136-156行，按照 ①→②→③→④→⑤ 的顺序讲清楚。')

doc.add_page_break()

# ===================================================================
#  七、好友管理 — 代码对照
# ===================================================================
doc.add_heading('七、【关键功能】好友管理 - 代码对照', level=1)

doc.add_paragraph('好友管理是功能最复杂的模块，涉及 4 种状态转换和 3 个选项卡。')

doc.add_heading('7.1 页面结构', level=2)
add_code_ref('Friends.vue 完整文件', 'src/views/Friends.vue', '共150行')
add_code_ref('Vuex friends 模块', 'src/store/friends.js', '共110行')

doc.add_paragraph('Friends.vue 使用 el-tabs 分为三个选项卡（Tab），用 activeTab 控制显示哪个：')
add_code_block('Friends.vue — Tab 结构',
    '<el-tabs v-model="activeTab">\n'
    '  <el-tab-pane label="🔍 搜索用户" name="search">  ...  </el-tab-pane>\n'
    '  <el-tab-pane label="👫 好友列表" name="friends"> ...  </el-tab-pane>\n'
    '  <el-tab-pane label="📩 请求" name="requests">    ...  </el-tab-pane>\n'
    '</el-tabs>'
)

doc.add_heading('7.2 好友状态机', level=2)

p = doc.add_paragraph()
p.add_run('核心设计：getFriendshipStatus 工具函数').bold = True
add_code_ref('状态判断函数', 'src/store/friends.js', '末尾第107-114行')
add_code_block('friends.js — getFriendshipStatus',
    'function getFriendshipStatus(friendships, userId1, userId2) {\n'
    '  const f = friendships.find(f =>\n'
    '    (f.fromUserId === userId1 && f.toUserId === userId2) ||\n'
    '    (f.fromUserId === userId2 && f.toUserId === userId1)\n'
    '  )\n'
    '  if (!f) return "none"                          // 没有关系\n'
    '  if (f.status === "confirmed") return "friends"  // 已是好友\n'
    '  return f.fromUserId === userId1 ? "sent" : "pending"  // 我发的/我收到的\n'
    '}'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('五种状态对应 UI：').bold = True

st_rows = [
    ('status', 'friendships 条件', 'UI 显示', '文件：模板位置'),
    ('none', '无记录', '➕ 加好友', 'Friends.vue 第32行：v-if="u.friendshipStatus === \'none\'"'),
    ('sent', 'fromUserId=我, status=pending', '⏳ 已发送 + 撤回', 'Friends.vue 第33行：v-else-if="sent"'),
    ('pending', 'toUserId=我, status=pending', '✅ 接受 + ❌ 拒绝', 'Friends.vue 第36行：v-else-if="pending"'),
    ('friends', 'status=confirmed', '朋友（绿色标签）', 'Friends.vue 第40行：v-else-if="friends"'),
    ('self', 'userId1 === userId2', '不显示操作按钮', '逻辑在 UserDetail 中处理'),
]
st = doc.add_table(rows=len(st_rows), cols=4, style='Light Grid Accent 1')
st.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(st_rows):
    for c, val in enumerate(row):
        st.rows[i].cells[c].text = val

doc.add_paragraph()

doc.add_heading('7.3 搜索用户（带防抖）', level=2)
add_code_ref('搜索输入框', 'src/views/Friends.vue', '第10行：v-model="searchQuery" @input="onSearch"')
add_code_ref('防抖实现', 'src/views/Friends.vue', '第90-96行：setTimeout + clearTimeout')

add_code_block('Friends.vue — 防抖搜索',
    'onSearch() {\n'
    '  clearTimeout(this.searchTimer)\n'
    '  this.searchTimer = setTimeout(async () => {\n'
    '    if (!this.searchQuery.trim()) { this.searchResults = []; return }\n'
    '    await this.$store.dispatch("friends/search", this.searchQuery)\n'
    '  }, 300)   // 300ms 防抖\n'
    '}'
)

add_code_ref('friends/search action（含状态判定）', 'src/store/friends.js', '第45-62行')

doc.add_heading('7.4 发送 / 接受 / 拒绝 / 撤回 / 删除好友', level=2)

p = doc.add_paragraph()
p.add_run('sendRequest → POST /friendships + 自动生成通知').bold = True
add_code_block('friends.js — sendRequest action',
    'async sendRequest({ dispatch, rootState }, toUserId) {\n'
    '  // ① 创建好友请求记录\n'
    '  await request.post("/friendships", {\n'
    '    fromUserId: user.id, toUserId, status: "pending", createdAt: Date.now()\n'
    '  })\n'
    '  // ② 同时发送好友通知\n'
    '  await request.post("/notifications", {\n'
    '    userId: toUserId, type: "friend_request",\n'
    '    fromUserId: user.id, fromUsername: user.nickname || user.username,\n'
    '    postId: null, commentText: null, read: false, createdAt: Date.now()\n'
    '  })\n'
    '  await dispatch("loadAll")  // 刷新好友数据\n'
    '}'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('acceptRequest → PATCH status="confirmed"').bold = True
add_code_block('friends.js — acceptRequest action',
    'async acceptRequest({ dispatch }, { friendshipId }) {\n'
    '  await request.patch(`/friendships/${friendshipId}`, { status: "confirmed" })\n'
    '  await dispatch("loadAll")\n'
    '}'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('rejectRequest / remove / cancelRequest → DELETE 记录').bold = True
add_code_block('friends.js — 删除相关操作',
    'async rejectRequest({ dispatch }, friendshipId) {\n'
    '  await request.delete(`/friendships/${friendshipId}`)\n'
    '  await dispatch("loadAll")\n'
    '},\n'
    'async remove({ dispatch, rootState }, userId) {\n'
    '  // 找到双方的好友关系记录后 DELETE\n'
    '  const toRemove = friendships.find(f =>\n'
    '    f.status === "confirmed" && ( (f.fromUserId===currentId && f.toUserId===userId) || ... ))\n'
    '  if (toRemove) await request.delete(`/friendships/${toRemove.id}`)\n'
    '  await dispatch("loadAll")\n'
    '}'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('💡 答辩要点：').bold = True
p.add_run('friendships 表用 status: "pending" / "confirmed" 区分状态，'
          'fromUserId / toUserId 记录方向。所有增删改操作后都 dispatch("loadAll") 刷新数据，'
          '确保好友列表、收到的请求、已发送的请求三个列表同步更新。')

doc.add_page_break()

# ===================================================================
#  八、通知系统 — 代码对照
# ===================================================================
doc.add_heading('八、【关键功能】通知系统 - 代码对照', level=1)

doc.add_heading('8.1 通知的自动生成', level=2)
doc.add_paragraph('通知不是独立触发的，而是嵌入在其他功能中自动生成：')

notif_rows = [
    ('操作', '在哪个 action 中生成', '通知 type'),
    ('点赞别人动态', 'posts.js toggleLike 第146行', 'like'),
    ('评论别人动态', 'posts.js addComment 第164行', 'comment'),
    ('发送好友请求', 'friends.js sendRequest', 'friend_request'),
    ('对方接受好友', '（目前未实现自动通知）', 'friend_accepted'),
]
nt = doc.add_table(rows=len(notif_rows), cols=3, style='Light Grid Accent 1')
nt.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(notif_rows):
    for c, val in enumerate(row):
        nt.rows[i].cells[c].text = val

doc.add_paragraph()
doc.add_paragraph('例如 toggleLike 中生成通知的代码就在 posts.js 的 146-150 行，紧跟在点赞操作之后——这说明点赞和通知是同一个事务的一部分。')

doc.add_heading('8.2 通知列表页', level=2)
add_code_ref('Notifications.vue 完整', 'src/views/Notifications.vue', '共70行')

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('通知类型图标映射（template 第19-26行）：').bold = True
add_code_block('Notifications.vue — 类型图标映射',
    '<span v-if="n.type === \'like\'">❤️</span>\n'
    '<span v-else-if="n.type === \'comment\'">💬</span>\n'
    '<span v-else-if="n.type === \'friend_request\'">👋</span>\n'
    '<span v-else-if="n.type === \'friend_accepted\'">✅</span>'
)

doc.add_paragraph()
p = doc.add_paragraph()
p.add_run('未读标记：蓝色小圆点').bold = True
add_code_block('Notifications.vue — 未读圆点',
    '<div v-if="!n.read" style="width:8px;height:8px;border-radius:50%;\n'
    '  background:var(--el-color-primary);flex-shrink:0;margin-top:6px;">\n'
    '</div>'
)

doc.add_heading('8.3 三种操作', level=2)
add_code_ref('markRead', 'src/store/notifications.js', '第35行：PATCH /notifications/{id} → read:true')
add_code_ref('markAllRead', 'src/store/notifications.js', '第40行：遍历所有通知逐个 PATCH')
add_code_ref('clearAll', 'src/store/notifications.js', '第50行：遍历所有通知逐个 DELETE')

p = doc.add_paragraph()
p.add_run('导航栏未读数：').bold = True
add_code_ref('unreadCount getter', 'src/store/notifications.js', '第10行')
add_code_block('notifications.js — unreadCount 计算',
    'unreadCount: state => state.items.filter(n => !n.read).length'
)

add_code_ref('el-badge 绑定', 'src/components/NavBar.vue', '第20-23行')
add_code_block('NavBar.vue — 通知角标',
    '<el-badge v-if="unreadCount > 0"\n'
    '  :value="unreadCount > 99 ? \'99+\' : unreadCount" :max="99">\n'
    '  通知\n'
    '</el-badge>'
)

doc.add_page_break()

# ===================================================================
#  九、个人主页与编辑资料
# ===================================================================
doc.add_heading('九、个人主页与编辑资料', level=1)

doc.add_heading('9.1 个人主页', level=2)
add_code_ref('Profile.vue 完整文件', 'src/views/Profile.vue', '共110行')

doc.add_paragraph('Profile.vue 的布局：')
doc.add_paragraph('资料卡片（头像 + 昵称 + @用户名 + 简介 + 性别 + 生日）', style='List Bullet')
doc.add_paragraph('"✏️ 编辑资料"按钮 → 展开/收起编辑区域', style='List Bullet')
doc.add_paragraph('el-form 编辑表单（昵称+头像+简介+性别+生日）', style='List Bullet')
doc.add_paragraph('"我的动态"区域：筛选 feedPosts 中 userId === 当前用户', style='List Bullet')

doc.add_heading('9.2 编辑资料', level=2)
add_code_ref('saveProfile 方法', 'src/views/Profile.vue', '第86-94行')
add_code_ref('updateProfile action', 'src/store/auth.js', '第79-88行')

add_code_block('auth.js — updateProfile action',
    'async updateProfile({ commit, state }, fields) {\n'
    '  if (!state.user) return false\n'
    '  try {\n'
    '    const res = await request.patch(`/users/${state.user.id}`, fields)\n'
    '    const updated = { ...state.user, ...res }\n'
    '    commit("SET_USER", updated)\n'
    '    sessionStorage.setItem("sn_user", JSON.stringify(updated))\n'
    '    return true\n'
    '  } catch (e) { return false }\n'
    '}'
)
doc.add_paragraph('PATCH /users/{id} 只发送修改的字段。更新后同步 Vuex state 和 sessionStorage。')

doc.add_page_break()

# ===================================================================
#  十、用户详情页 & 搜索
# ===================================================================
doc.add_heading('十、用户详情页 & 搜索', level=1)

doc.add_heading('10.1 用户详情页', level=2)
add_code_ref('UserDetail.vue 完整', 'src/views/UserDetail.vue', '共60行')
add_code_ref('用户的动态筛选', 'src/views/UserDetail.vue', '第50-55行')
doc.add_paragraph('根据路由参数 userId 加载用户资料和其所有动态。非好友也能查看用户的公开动态。')

doc.add_heading('10.2 用户搜索', level=2)
add_code_ref('Search.vue 完整', 'src/views/Search.vue', '共40行')
add_code_ref('searchUsers action', 'src/store/users.js', '第18-30行')
add_code_block('users.js — searchUsers',
    'async searchUsers({ commit }, query) {\n'
    '  const allUsers = await request.get("/users")\n'
    '  const q = query.toLowerCase()\n'
    '  return allUsers\n'
    '    .filter(u =>\n'
    '      u.username.toLowerCase().includes(q) ||\n'
    '      (u.nickname || \'\').toLowerCase().includes(q)\n'
    '    )\n'
    '    .map(u => { const { password: _pw2, ...safe2 } = u; return safe2 })\n'
    '}'
)
doc.add_paragraph('不区分大小写的模糊搜索，排除 password 字段后返回。支持 ?q=xxx URL 参数搜索。')

doc.add_page_break()

# ===================================================================
#  十一、路由一览
# ===================================================================
doc.add_heading('十一、路由系统一览', level=1)
add_code_ref('路由定义 + 导航守卫（完整）', 'src/router/index.js', '共55行')

route_rows = [
    ('路径', '名称', 'meta 权限', '说明', '文件'),
    ('/', 'Home', 'requiresAuth', '首页动态流', 'views/Home.vue'),
    ('/login', 'Login', 'guest', '登录', 'views/Login.vue'),
    ('/register', 'Register', 'guest', '注册', 'views/Register.vue'),
    ('/profile', 'Profile', 'requiresAuth', '个人主页', 'views/Profile.vue'),
    ('/user/:userId', 'UserDetail', 'requiresAuth', '用户详情（带参）', 'views/UserDetail.vue'),
    ('/post/:postId', 'PostDetail', 'requiresAuth', '动态详情（带参）', 'views/PostDetail.vue'),
    ('/friends', 'Friends', 'requiresAuth', '好友管理', 'views/Friends.vue'),
    ('/notifications', 'Notifications', 'requiresAuth', '通知', 'views/Notifications.vue'),
    ('/search?q=', 'Search', 'requiresAuth', '搜索（query参数）', 'views/Search.vue'),
    ('/settings', 'Settings', 'requiresAuth', '设置', 'views/Settings.vue'),
    ('/about', 'About', '公开', '关于', 'views/About.vue'),
    ('/messages', 'Messages', 'requiresAuth', '消息（预留）', 'views/Messages.vue'),
    ('/:pathMatch(.*)*', '—', '—', '404重定向首页', '—'),
]
rt = doc.add_table(rows=len(route_rows), cols=5, style='Light Grid Accent 1')
rt.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(route_rows):
    for c, val in enumerate(row):
        rt.rows[i].cells[c].text = val

doc.add_paragraph()
doc.add_paragraph('✅ 13条路由（≥10要求） ✅ 3条带参数路由（/user/:userId, /post/:postId, /search?q=） ✅ 导航守卫鉴权')
doc.add_paragraph('路由全部使用懒加载：() => import()，好处是按需加载减少首屏体积。')

doc.add_page_break()

# ===================================================================
#  十二、Vuex Store 模块速查
# ===================================================================
doc.add_heading('十二、Vuex Store 模块速查 — 每个 action 做什么', level=1)

doc.add_paragraph('总共 5 个 Vuex 模块（namespaced: true），每个模块的 action 解释如下。老师说"每个 action 干什么"时打开对应文件直接讲。')

doc.add_heading('📦 auth（认证模块）— src/store/auth.js', level=2)

auth_rows = [
    ('action', '干什么', '一句话', 'API 调用'),
    ('login', '登录', '按用户名/邮箱查用户 → 比对密码 → 存 Vuex + sessionStorage', 'GET /users?username=xxx'),
    ('register', '注册', '查重用户名和邮箱 → POST 新用户 → 自动登录', 'GET /users?username=xxx + POST /users'),
    ('logout', '退出', '清 Vuex user → 清 sessionStorage → 跳转登录页', '无API调用（仅前端操作）'),
    ('updateProfile', '编辑资料', 'PATCH 更新昵称/头像/简介/性别/生日 → 更新Vuex + sessionStorage', 'PATCH /users/{id}'),
    ('initAuth', '恢复登录态', '页面刷新时从 sessionStorage 读回用户数据', '无API调用（仅读sessionStorage）'),
]
aut = doc.add_table(rows=len(auth_rows), cols=4, style='Light Grid Accent 1')
aut.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(auth_rows):
    for c, val in enumerate(row):
        aut.rows[i].cells[c].text = val

doc.add_paragraph()
doc.add_heading('📦 posts（动态模块）— src/store/posts.js', level=2)

post_rows = [
    ('action', '干什么', '一句话', 'API 调用'),
    ('loadFeed', '加载首页动态流', '并行拉5个API→筛选自己+好友的动态→关联用户名/点赞/评论→按时间排序', '并行 GET: /users+/friendships+/posts+/likes+/comments'),
    ('loadPost', '加载单条动态', '拉单条post+用户+点赞+评论→组装成完整对象', 'GET /posts/{id} + /users + /likes?postId= + /comments?postId='),
    ('publishPost', '发布动态', 'POST 新动态→ commit ADD_POST 立即刷新首页列表', 'POST /posts'),
    ('deletePost', '删除动态', 'DELETE 动态 + 级联删该动态的点赞和评论', 'DELETE /posts/{id} + DELETE /likes/{id} + DELETE /comments/{id}'),
    ('toggleLike', '点赞/取消', '查是否已点赞→有则删/无则加→给别人点赞自动发通知→刷新点赞列表', 'GET /likes?postId=x&userId=y + POST/DELETE /likes'),
    ('addComment', '发表评论', 'POST 评论→commit 立即显示→给别人评论自动发通知', 'POST /comments + GET /posts/{id} + POST /notifications'),
]
pot = doc.add_table(rows=len(post_rows), cols=4, style='Light Grid Accent 1')
pot.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(post_rows):
    for c, val in enumerate(row):
        pot.rows[i].cells[c].text = val

doc.add_paragraph()
doc.add_heading('📦 friends（好友模块）— src/store/friends.js', level=2)

fri_rows = [
    ('action', '干什么', '一句话', 'API 调用'),
    ('loadAll', '加载好友数据', '拉 friendships + users → 分三类：好友列表/收到的请求/已发送的请求', 'GET /friendships + GET /users'),
    ('search', '搜索用户', '拉所有用户→关键词模糊匹配→过滤掉自己→标注好友状态', 'GET /users + GET /friendships（前端过滤）'),
    ('sendRequest', '发送好友请求', 'POST friendship(pending) + POST 通知给被请求方 → 刷新', 'POST /friendships + POST /notifications'),
    ('acceptRequest', '接受好友请求', 'PATCH friendship status→confirmed → 刷新', 'PATCH /friendships/{id}'),
    ('rejectRequest', '拒绝好友请求', 'DELETE friendship 记录 → 刷新', 'DELETE /friendships/{id}'),
    ('remove', '删除好友', '找到双方的关系记录 → DELETE → 刷新', 'GET /friendships + DELETE /friendships/{id}'),
    ('cancelRequest', '撤回请求', '找到待处理的请求记录 → DELETE → 刷新', 'GET /friendships + DELETE /friendships/{id}'),
]
frt = doc.add_table(rows=len(fri_rows), cols=4, style='Light Grid Accent 1')
frt.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(fri_rows):
    for c, val in enumerate(row):
        frt.rows[i].cells[c].text = val

doc.add_paragraph()
doc.add_heading('📦 notifications（通知模块）— src/store/notifications.js', level=2)

noti_rows = [
    ('action', '干什么', '一句话', 'API 调用'),
    ('load', '加载通知', '拉当前用户所有通知 → 按时间倒序排列', 'GET /notifications?userId=xxx'),
    ('markRead', '标记单条已读', '点一条通知 → PATCH read:true → 蓝点消失', 'PATCH /notifications/{id}'),
    ('markAllRead', '全部标记已读', '遍历所有未读通知挨个 PATCH → 角标归零', '遍历 PATCH /notifications/{id}'),
    ('clearAll', '清除全部通知', '遍历所有通知挨个 DELETE → 列表清空（不可恢复）', '遍历 DELETE /notifications/{id}'),
]
nit = doc.add_table(rows=len(noti_rows), cols=4, style='Light Grid Accent 1')
nit.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(noti_rows):
    for c, val in enumerate(row):
        nit.rows[i].cells[c].text = val

doc.add_paragraph()
doc.add_heading('📦 users（用户查询模块）— src/store/users.js', level=2)

user_rows = [
    ('action', '干什么', '一句话', 'API 调用'),
    ('loadUserProfile', '加载用户资料', 'GET /users/{id} → 去掉 password → 存 state.userProfile', 'GET /users/{id}'),
    ('searchUsers', '搜索用户', '拉所有用户 → 模糊匹配用户名/昵称 → 去掉 password', 'GET /users（前端过滤）'),
]
urt = doc.add_table(rows=len(user_rows), cols=4, style='Light Grid Accent 1')
urt.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(user_rows):
    for c, val in enumerate(row):
        urt.rows[i].cells[c].text = val

doc.add_paragraph()
doc.add_page_break()

# ===================================================================
#  十三、完整代码索引表（老师问到直接定位）
# ===================================================================

doc.add_paragraph('下表汇总了所有核心功能的源代码位置，答辩时老师随时可能指着其中一行问"这是干什么的"。')

idx_rows = [
    ('老师问', '回答', '文件', '行号'),
    ('项目入口在哪', 'main.js，挂载 Vuex + Router + Element Plus', 'src/main.js', '全部'),
    ('根组件在哪，做了什么', 'App.vue，created 调 initAuth 恢复登录态，根据 isLoggedIn 显示 NavBar', 'src/App.vue', '第10-14行'),
    ('路由在哪定义', 'router/index.js 的 routes 数组', 'src/router/index.js', '第5-55行'),
    ('导航守卫怎么做的', 'router.beforeEach 检查 isLoggedIn 和 meta', 'src/router/index.js', '第59-70行'),
    ('Axios 实例在哪', 'utils/request.js 的 axios.create', 'src/utils/request.js', '第3-5行'),
    ('为什么请求是 /api/users', 'axios baseURL="/api" + 代理转发到3001', 'utils/request.js + vue.config.js', '第4行 + 第7行'),
    ('token 怎么注入的', '请求拦截器从 sessionStorage 读 token 塞 Header', 'src/utils/request.js', '第8-16行'),
    ('响应拦截器做了什么', 'response => response.data，只拿纯净 JSON', 'src/utils/request.js', '第20行'),
    ('登录逻辑在哪', 'auth.js 的 login action', 'src/store/auth.js', '第24-47行'),
    ('注册逻辑在哪', 'auth.js 的 register action', 'src/store/auth.js', '第49-76行'),
    ('发布动态在哪', 'posts.js 的 publishPost action', 'src/store/posts.js', '第106-119行'),
    ('动态流加载在哪', 'posts.js 的 loadFeed action', 'src/store/posts.js', '第38-80行'),
    ('点赞在哪', 'posts.js 的 toggleLike action', 'src/store/posts.js', '第136-156行'),
    ('评论在哪', 'posts.js 的 addComment action', 'src/store/posts.js', '第157-171行'),
    ('好友搜索在哪', 'friends.js 的 search action', 'src/store/friends.js', '第45-62行'),
    ('好友请求在哪', 'friends.js 的 sendRequest action', 'src/store/friends.js', '第64-74行'),
    ('接受好友请求在哪', 'friends.js 的 acceptRequest action', 'src/store/friends.js', '第76-79行'),
    ('删除好友在哪', 'friends.js 的 remove action', 'src/store/friends.js', '第84-92行'),
    ('通知加载在哪', 'notifications.js 的 load action', 'src/store/notifications.js', '第18-26行'),
    ('标记已读在哪', 'notifications.js 的 markRead action', 'src/store/notifications.js', '第35-38行'),
    ('打开评论页面的按钮在哪', 'PostCard.vue 的 💬 评论按钮，@click="toggleComments"', 'src/components/PostCard.vue', '第21行'),
    ('展开评论区的模板在哪', 'PostCard.vue 的 v-if="showComments" transition 块', 'src/components/PostCard.vue', '第24-35行'),
    ('发送评论的方法在哪', 'PostCard.vue 的 submitComment', 'src/components/PostCard.vue', '第74-78行'),
    ('点赞按钮在哪', 'PostCard.vue 的 🤍/❤️ 按钮，@click="onLike"', 'src/components/PostCard.vue', '第8行'),
    ('点赞状态判断在哪', 'PostCard.vue 的 isLiked computed', 'src/components/PostCard.vue', '第58行'),
    ('好友页面分几个Tab', 'Friends.vue 的 el-tabs，3个 el-tab-pane', 'src/views/Friends.vue', '第9-43行'),
    ('通知导航栏角标在哪', 'NavBar.vue 的 el-badge', 'src/components/NavBar.vue', '第20-23行'),
    ('图片上传组件在哪', 'ImageUploader.vue 用 FileReader 转 Base64', 'src/components/ImageUploader.vue', '完整文件'),
    ('后端 API 有哪些', 'db.json 定义了7个端点', 'db.json', '所有'),
    ('app 用哪些 UI 组件', '17+ 种 Element Plus 组件', 'src/main.js', '全局注册'),
]
idx = doc.add_table(rows=len(idx_rows), cols=4, style='Light Grid Accent 1')
idx.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, row in enumerate(idx_rows):
    for c, val in enumerate(row):
        idx.rows[i].cells[c].text = val

doc.add_page_break()

# ===================================================================
#  十四、FAQ
# ===================================================================
doc.add_heading('十四、常见问题（附代码定位）', level=1)

faqs = [
    ('Q1: 页面加载一直骨架屏？',
     '后端没启动。检查 npm run api 是否运行，http://localhost:3001 能否访问。'),
    ('Q2: 为什么只能看自己和好友的动态？',
     'posts.js loadFeed 中 visibleIds 只包含 user.id + 好友ID（第52-57行）。'),
    ('Q3: 数据存哪了？刷新会不会丢？',
     '业务数据在 db.json（不丢）。登录态在 sessionStorage（关标签页丢）。'),
    ('Q4: 删除动态能恢复吗？',
     '删除时级联删除点赞和评论（posts.js 第127-131行），不能恢复。'),
    ('Q5: 通知消失后还能找回吗？',
     'clearAll 是 DELETE 操作（notifications.js 第49-56行），不可恢复。'),
    ('Q6: 点赞别人动态为什么自己也会被通知？',
     '看 posts.js 第146行（toggleLike）和第164行（addComment）：if (post.userId !== user.id) 有判断，不会给自己发通知。'),
    ('Q7: 加好友后为什么对方也能看到我了？',
     'friends 模块 loadAll 中，双向筛选好友（fromUserId 或 toUserId 匹配）。'),
    ('Q8: 为什么点发送评论后立即显示？',
     'commit("ADD_COMMENT") 在 POST 完成后立即执行（posts.js 第162行）。'),
    ('Q9: 如何在首页直接看到评论？',
     'PostCard 点击 💬 按钮展开评论区（PostCard.vue 第21行 toggleComments）。'),
    ('Q10: 前端怎么判断是登录态？',
     'auth.js getter: isLoggedIn = state => !!state.user（第12行）。'),
]

for q, a in faqs:
    p = doc.add_paragraph()
    p.add_run(q).bold = True
    p2 = doc.add_paragraph()
    p2.add_run(a)

# ===================================================================
#  保 存
# ===================================================================
output_path = os.path.join(os.path.dirname(__file__), 'SocialNet_用户说明文档_v3.docx')
doc.save(output_path)
print(f'文档已生成 -> {output_path}')
