from docx import Document
from docx.shared import Pt, RGBColor
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = '微软雅黑'
font.size = Pt(11)

# Title
title = doc.add_heading('SocialNet 答辩准备指南', level=0)
title.alignment = 1
doc.add_paragraph('基于 Vue 3 的社交网络平台 · 课程设计大作业').alignment = 1
doc.add_paragraph('')

def add_code_ref(desc, path):
    p = doc.add_paragraph()
    r = p.add_run('\U0001f4c1 ' + desc)
    r.bold = True
    r.font.size = Pt(10)
    p2 = doc.add_paragraph()
    r2 = p2.add_run('   文件路径：' + path)
    r2.font.size = Pt(9)
    r2.font.color.rgb = RGBColor(0x66, 0x66, 0x66)

# ============================================================
doc.add_heading('一、核心文件速查表', level=1)

ftable = doc.add_table(rows=12, cols=2, style='Light Grid Accent 1')
ftable.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(['文件', '说明']):
    ftable.rows[0].cells[i].text = h
fdata = [
    ['project-root/vue.config.js', '代理配置：/api/*→localhost:3001（前后端连接的关键）'],
    ['project-root/db.json', '后端数据源（json-server 读写，相当于数据库）'],
    ['project-root/src/main.js', '入口文件：注册 Vuex、Router、Element Plus'],
    ['project-root/src/App.vue', '根组件：导航栏 + router-view，启动时 initAuth 恢复登录态'],
    ['project-root/src/router/index.js', '13条路由定义 + 导航守卫 router.beforeEach'],
    ['project-root/src/utils/request.js', 'Axios 实例创建 + 请求拦截器（带token）+ 响应拦截器（剥数据）'],
    ['project-root/src/store/auth.js', 'Vuex：登录 / 注册 / 退出 / 更新资料（这里是实际发 request.get/post 的地方）'],
    ['project-root/src/store/posts.js', 'Vuex：动态发布 / 点赞 / 评论 / 加载列表'],
    ['project-root/src/store/friends.js', 'Vuex：好友请求 / 接受 / 拒绝 / 删除'],
    ['project-root/src/store/notifications.js', 'Vuex：通知加载 / 标记已读 / 清除'],
    ['project-root/src/store/users.js', 'Vuex：用户搜索 / 加载用户资料'],
]
for r, row in enumerate(fdata):
    for c, val in enumerate(row):
        ftable.rows[r+1].cells[c].text = val

doc.add_paragraph('')

# ============================================================
doc.add_heading('二、端口与通信', level=1)

doc.add_heading('开发时双服务', level=2)
table = doc.add_table(rows=3, cols=3, style='Light Grid Accent 1')
table.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(['服务', '端口', '用途']):
    table.rows[0].cells[i].text = h
for r, row in enumerate([['前端 (Vue DevServer)', '3000', '开发服务器，热更新'], ['后端 (JSON Server)', '3001', 'RESTful API，读写 db.json']]):
    for c, val in enumerate(row):
        table.rows[r+1].cells[c].text = val

doc.add_paragraph('')

doc.add_heading('请求完整链路（以登录为例，按实际执行顺序）', level=1)

steps = [
    ('第1步', '用户填写账号密码，点"登录"按钮', 'src/views/Login.vue', 'el-form 的 @submit.prevent 触发 handleLogin'),
    ('第2步', '调用 Vuex action → dispatch("auth/login")', 'src/views/Login.vue → src/store/auth.js', 'this.$store.dispatch("auth/login", form)'),
    ('第3步', 'Axios 发起 GET 请求 → request.get("/users")', 'src/store/auth.js 第27行', 'let users = await request.get("/users", { params: { username: credential } })'),
    ('第4步', '请求路径：localhost:3000/api/users?username=alice', '浏览器地址栏', '前端在3000端口，后端在3001，直接请求3001会跨域'),
    ('第5步', 'vue.config.js 代理拦截，转发到 3001 端口', 'project-root/vue.config.js', 'proxy: { "/api": { target: "http://localhost:3001" } }'),
    ('第6步', 'json-server 收到请求，查 db.json 的 users 数组', 'project-root/db.json', '?username=alice 条件筛选，返回匹配的用户JSON'),
    ('第7步', 'Axios 响应拦截器剥去包装，只返回纯净数据', 'src/utils/request.js 第17行', 'response => response.data，去掉 Axios 的 status/headers 等外层'),
    ('第8步', 'auth.js 拿到用户数据，做密码比对', 'src/store/auth.js 第32行', 'if (user.password !== password) → 密码错误'),
    ('第9步', '比对成功 → commit("SET_USER") 存 Vuex，写 sessionStorage', 'src/store/auth.js 第37-39行', '登录态持久化'),
    ('第10步', '页面跳转首页', 'src/router/index.js', 'router.push("/")'),
]
stable = doc.add_table(rows=len(steps)+1, cols=4, style='Light Grid Accent 1')
stable.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(['步骤', '发生了什么', '代码位置', '具体说明']):
    stable.rows[0].cells[i].text = h
for r, row in enumerate(steps):
    for c, val in enumerate(row):
        stable.rows[r+1].cells[c].text = val

doc.add_paragraph('')

# ============================================================
doc.add_heading('三、技术栈讲解', level=1)

doc.add_heading('1. Vue CLI 脚手架', level=2)
add_code_ref('项目配置文件', 'project-root/package.json')
doc.add_paragraph('使用 vue create 命令通过 Vue CLI 5 创建。CLI 自动生成 webpack 构建、babel 转译、eslint 规范等工程化配置。')

doc.add_heading('2. Vue Router（13条路由 / 3条带参路由）', level=2)
add_code_ref('路由定义 + 导航守卫', 'project-root/src/router/index.js')
doc.add_paragraph('3条带参数路由：')
rtable = doc.add_table(rows=4, cols=3, style='Light Grid Accent 1')
for i, h in enumerate(['路由', '参数类型', '示例']):
    rtable.rows[0].cells[i].text = h
for r, row in enumerate([['/user/:userId', 'params', '/user/1 → Alice主页'], ['/post/:postId', 'params', '/post/3 → 第3条动态'], ['/search?q=', 'query', '/search?q=alice → 搜索用户']]):
    for c, val in enumerate(row):
        rtable.rows[r+1].cells[c].text = val
doc.add_paragraph('')
p = doc.add_paragraph()
p.add_run('导航守卫：').bold = True
p.add_run('router.beforeEach 检查 Vuex 的 isLoggedIn，未登录访问需登录页面时自动跳到 /login，已登录访问登录页时自动跳到首页。')

doc.add_heading('3. Vuex 状态管理', level=2)
add_code_ref('Vuex 根', 'project-root/src/store/index.js')
add_code_ref('认证模块（登录/注册/退出）', 'project-root/src/store/auth.js')
add_code_ref('动态模块（发布/点赞/评论）', 'project-root/src/store/posts.js')
add_code_ref('好友模块（请求/接受/删除）', 'project-root/src/store/friends.js')
add_code_ref('通知模块（加载/标记已读）', 'project-root/src/store/notifications.js')
add_code_ref('用户模块（搜索/资料）', 'project-root/src/store/users.js')

doc.add_heading('4. Axios HTTP 请求', level=2)
add_code_ref('Axios 实例 + 拦截器', 'project-root/src/utils/request.js')
doc.add_paragraph('request.js 做了三件事：① axios.create 创建实例，设置 baseURL="/api"、超时10秒；② 请求拦截器：每次发请求前，从 sessionStorage 取出 token 塞进请求头；③ 响应拦截器：返回数据时剥掉 Axios 包装，只留纯净 JSON。')
doc.add_paragraph('实际发 request.get/post 的代码在各个 store/*.js 里（auth.js 登录、posts.js 动态、friends.js 好友），它们通过 import request from "../utils/request" 引入 Axios 实例来发请求。')

doc.add_heading('5. Element Plus UI', level=2)
add_code_ref('全局注册', 'project-root/src/main.js')
doc.add_paragraph('使用了10+种组件：el-button（按钮）、el-card（卡片容器）、el-form + el-input（表单）、el-tabs（选项卡）、el-badge（未读标记）、el-avatar（头像）、el-menu（导航栏）、el-image（图片）、el-date-picker（日期选择）、el-popconfirm（删除确认）等。')

doc.add_heading('6. RESTful API + json-server', level=2)
add_code_ref('数据源', 'project-root/db.json')
doc.add_paragraph('后端使用 json-server（版本0.17.4），把 db.json 作为数据源，自动生成完整的 RESTful API，共7个端点：')
etable = doc.add_table(rows=8, cols=3, style='Light Grid Accent 1')
for i, h in enumerate(['端点', 'HTTP方法', '说明']):
    etable.rows[0].cells[i].text = h
for r, row in enumerate([['/users', 'GET/POST/PATCH/DELETE', '用户注册登录、资料管理'], ['/posts', 'GET/POST/DELETE', '动态发布、获取、删除'], ['/comments', 'GET/POST/DELETE', '评论增删查'], ['/likes', 'GET/POST/DELETE', '点赞/取消'], ['/friendships', 'GET/POST/PATCH/DELETE', '好友关系管理'], ['/notifications', 'GET/POST/PATCH/DELETE', '通知创建、标记已读'], ['/messages', 'GET/POST', '私信（预留功能）']]):
    for c, val in enumerate(row):
        etable.rows[r+1].cells[c].text = val

doc.add_paragraph('')

# ============================================================
doc.add_heading('四、高频答辩问题', level=1)

qa = [
    ('Q1：前后端怎么连接的？',
     '答：两个终端分别启动 npm run api（json-server:3001）和 npm run serve（Vue:3000）。前端 vue.config.js 配置代理，把 /api/* 的请求自动转发到 http://localhost:3001，解决跨域问题。'),
    ('Q2：登录数据怎么验证的？',
     '答：Axios 发 GET 请求到 /users?username=xxx，json-server 从 db.json 查到该用户数据返回，前端 src/store/auth.js 里做密码比对。生产环境密码验证应该在后端做，但 json-server 只提供数据查询，没有业务逻辑能力。'),
    ('Q3：数据存在哪？刷新会丢吗？',
     '答：业务数据存在 db.json（json-server 读写，关了重开还在）。登录态存在浏览器 sessionStorage，关标签页自动清除。刷新时 App.vue 的 created 调用 initAuth 从 sessionStorage 恢复登录态。'),
    ('Q4：Vuex 和 Pinia 有什么区别？',
     '答：课程要求用 Vuex。Vuex 采用 state→getters→mutations→actions 单向数据流，commit 触发 mutation 修改状态，数据变更可追踪可调试。'),
    ('Q5：导航守卫怎么工作的？',
     '答：在 src/router/index.js 的 router.beforeEach 中，每次路由跳转前检查 Vuex 的 isLoggedIn 状态。需登录但未登录→跳到 /login；已登录访问登录页→跳到首页。'),
    ('Q6：为什么没有用数据库？',
     '答：开发阶段用 json-server 替代真实数据库，零配置免安装，db.json 作为数据源自动生成 RESTful API。上线时只需改 Axios 的 baseURL 指向真实后端，前端代码不用动。'),
]

for q, a in qa:
    doc.add_heading(q, level=2)
    doc.add_paragraph(a)

# ============================================================
doc.add_heading('五、答辩演示流程', level=1)

demo = [
    ('1. 启动演示', '开两个终端：npm run api（后端3001）+ npm run serve（前端3000）'),
    ('2. 登录', 'alice / 123456 → 登录成功，展示输错密码时的错误提示'),
    ('3. 首页动态流', '12条动态 → 点赞 → 评论 → 点击"详情"进 PostDetail'),
    ('4. 发布动态', '展开发布框 → 输入文字 → 从本地选图片 → 发布'),
    ('5. 好友管理', '好友列表 → 搜索用户 → 发送请求 → 接受/拒绝'),
    ('6. 个人主页', '编辑资料 → 改昵称/简介/性别/生日 → 保存'),
    ('7. 通知列表', '未读通知 → 点击标记已读 → 全部已读 → 清除'),
    ('8. 路由演示', '/user/1（用户详情） /post/3（动态详情） /search?q=bob（搜索）'),
    ('9. 代码讲解', 'router/index.js（路由守卫） store/auth.js（Vuex+Vuex action发request.get） utils/request.js（Axios拦截器） vue.config.js（代理配置）'),
    ('10. 老师提问', ''),
]

for title, desc in demo:
    p = doc.add_paragraph()
    p.add_run(title).bold = True
    doc.add_paragraph(desc)

# ============================================================
doc.add_heading('六、被问"点击事件在哪里"的速查', level=1)

ctable = doc.add_table(rows=10, cols=3, style='Light Grid Accent 1')
ctable.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, h in enumerate(['老师问', '回答', '具体位置']):
    ctable.rows[0].cells[i].text = h
cdata = [
    ['登录按钮的点击事件在哪', '@submit.prevent="handleLogin"\n表单提交触发', 'Login.vue 的 <el-form> 上'],
    ['点赞按钮的点击在哪', '@click="onLike"\n→dispatch("posts/toggleLike")', 'PostCard.vue 的 <el-button> 上'],
    ['Vuex action 在哪', 'actions 下的 login / register 等方法', 'src/store/auth.js / posts.js / friends.js'],
    ['Axios 实例在哪', 'axios.create 创建的 service', 'src/utils/request.js'],
    ['具体发 request.get 在哪', '各个 store/*.js 的 action 里\nimport request from "../utils/request"', 'src/store/auth.js / posts.js / friends.js'],
    ['路由在哪定义', 'routes 数组里', 'src/router/index.js'],
    ['导航守卫在哪', 'router.beforeEach', 'src/router/index.js 底部'],
    ['代理配置在哪', 'devServer.proxy', 'project-root/vue.config.js'],
    ['db.json 数据在哪', 'users/posts/likes 等数组', 'project-root/db.json'],
]
for r, row in enumerate(cdata):
    for c, val in enumerate(row):
        ctable.rows[r+1].cells[c].text = val

# ============================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'SocialNet_defense_v2.docx')
doc.save(output_path)
print('OK')
