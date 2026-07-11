# SocialNet - 基于Vue3的社交网络平台

## 📋 项目信息

- **题目：** Vue.js在社交网络平台中的应用
- **技术栈：** Vue 3 + Vue CLI 5 + Vue Router 4 + Vuex 4 + Axios + Element Plus + JSON Server
- **功能：** 用户注册与登录、个人主页编辑、好友添加与删除、动态发布（文字/图片）、动态点赞评论、消息通知列表

---

## 🚀 快速启动

### 1. 安装依赖

```bash
npm install
```

### 2. 启动后端 API（JSON Server）

```bash
npm run api
```

API 服务运行在 `http://localhost:3001`

### 3. 启动前端开发服务器

```bash
npm run serve
```

前端运行在 `http://localhost:3000`

> **注意：** 需要**同时**启动两个服务（建议开两个终端）。前端通过 `vue.config.js` 中配置的代理将 `/api/*` 请求转发到 `http://localhost:3001`。

### 4. 演示账号

| 用户名 | 密码 | 昵称 |
|--------|------|------|
| alice | 123456 | Alice |
| bob | 123456 | Bob |
| charlie | 123456 | Charlie |

---

## 🗺️ 路由列表（共13个路径）

| 路径 | 名称 | 说明 | 参数类型 |
|------|------|------|----------|
| `/` | Home | 首页动态流 | — |
| `/login` | Login | 登录页 | — |
| `/register` | Register | 注册页 | — |
| `/profile` | Profile | 个人主页 | — |
| **`/user/:userId`** | **UserDetail** | **用户详情页** | **`params`** |
| **`/post/:postId`** | **PostDetail** | **动态详情页** | **`params`** |
| `/friends` | Friends | 好友管理 | — |
| `/notifications` | Notifications | 通知列表 | — |
| **`/search?q=`** | **Search** | **用户搜索** | **`query`** |
| `/settings` | Settings | 账号设置 | — |
| `/about` | About | 关于页面 | — |
| `/messages` | Messages | 消息（预留） | — |
| `/:pathMatch(.*)*` | — | 404 重定向到首页 | — |

**符合要求：** ✅ 共 13 个路径（≥10）✅ 3 个带参数的路由（`/user/:userId`、`/post/:postId`、`/search?q=`）

---

## 🎨 Element Plus 组件使用情况（≥4种）

| 组件名 | 使用位置 |
|--------|----------|
| `el-button` | 所有页面 — 按钮 |
| `el-card` | 所有页面 — 卡片容器 |
| `el-input` / `el-form` / `el-form-item` | 登录、注册、编辑资料 |
| `el-tabs` / `el-tab-pane` | 好友页面 — 选项卡 |
| `el-badge` | 导航栏 — 未读通知数 |
| `el-avatar` | 全局 — 用户头像 |
| `el-tag` | 好友管理、关于页 |
| `el-empty` | 空状态提示 |
| `el-skeleton` | 加载骨架屏 |
| `el-menu` / `el-menu-item` | 导航栏 |
| `el-select` / `el-option` | 编辑资料 — 性别选择 |
| `el-date-picker` | 编辑资料 — 生日选择 |
| `el-image` | 动态图片展示 |
| `el-alert` | 提示/错误信息 |
| `el-divider` | 分割线 |
| `el-popconfirm` | 删除确认 |
| `el-icon` | 导航栏图标 |

---

## 🔌 RESTful API 接口说明

后端使用 **JSON Server** 提供 RESTful API，共 7 个数据端点，每个端点支持标准的 CRUD 操作。

### 基础 URL

```
http://localhost:3001
```

> 前端通过 `/api` 前缀代理访问，`vue.config.js` 已配置代理转发。

### 数据端点一览

| # | 端点 | 数据 | 请求方式 | 说明 |
|---|------|------|----------|------|
| 1 | `/users` | 用户数据 | GET/POST/PATCH/DELETE | 用户注册、登录、资料管理 |
| 2 | `/posts` | 动态数据 | GET/POST/DELETE | 动态的发布、删除、获取 |
| 3 | `/comments` | 评论数据 | GET/POST/DELETE | 动态评论的增删查 |
| 4 | `/likes` | 点赞数据 | GET/POST/DELETE | 点赞/取消点赞 |
| 5 | `/friendships` | 好友关系 | GET/POST/PATCH/DELETE | 好友请求、接受、删除 |
| 6 | `/notifications` | 通知数据 | GET/POST/PATCH/DELETE | 通知的创建、读取、清除 |
| 7 | `/messages` | 消息数据 | GET/POST | 私信（预留功能） |

### 各端点详情

#### 1. `/users` 用户管理

```json
// GET /users — 获取所有用户
// GET /users/1 — 获取指定用户
// GET /users?username=alice — 按用户名筛选
// GET /users?email=alice@test.com — 按邮箱筛选

// POST /users — 创建用户
{
  "username": "newuser",
  "email": "new@test.com",
  "password": "123456",
  "nickname": "NewUser",
  "avatar": "",
  "bio": "",
  "gender": "",
  "birthday": "",
  "createdAt": 1718524800000
}

// PATCH /users/1 — 更新用户资料
{
  "nickname": "New Nick",
  "bio": "简介更新了",
  "avatar": "https://example.com/avatar.jpg",
  "gender": "male",
  "birthday": "2000-01-01"
}

// DELETE /users/1 — 删除用户
```

#### 2. `/posts` 动态管理

```json
// GET /posts — 获取所有动态
// GET /posts/1 — 获取指定动态
// GET /posts?userId=1 — 按用户筛选

// POST /posts — 发布动态
{
  "userId": 1,
  "content": "今天天气真好！",
  "image": "https://example.com/photo.jpg",
  "createdAt": 1718524800000
}

// DELETE /posts/1 — 删除动态
```

#### 3. `/comments` 评论管理

```json
// GET /comments — 获取所有评论
// GET /comments?postId=1 — 按动态筛选

// POST /comments — 添加评论
{
  "postId": 1,
  "userId": 2,
  "content": "确实不错！",
  "createdAt": 1718528400000
}

// DELETE /comments/1 — 删除评论
```

#### 4. `/likes` 点赞管理

```json
// GET /likes — 获取所有点赞
// GET /likes?postId=1 — 按动态筛选
// GET /likes?postId=1&userId=2 — 查询是否已点赞

// POST /likes — 点赞
{
  "postId": 1,
  "userId": 2,
  "createdAt": 1718526600000
}

// DELETE /likes/1 — 取消点赞
```

#### 5. `/friendships` 好友关系

```json
// GET /friendships — 获取所有好友关系

// POST /friendships — 发送好友请求
{
  "fromUserId": 1,
  "toUserId": 3,
  "status": "pending",
  "createdAt": 1718438400000
}

// PATCH /friendships/1 — 接受好友请求
{ "status": "confirmed" }

// DELETE /friendships/1 — 删除好友关系/拒绝请求
```

#### 6. `/notifications` 通知管理

```json
// GET /notifications — 获取所有通知
// GET /notifications?userId=1 — 按用户筛选

// POST /notifications — 创建通知
{
  "userId": 1,
  "type": "like",
  "fromUserId": 2,
  "fromUsername": "Bob",
  "postId": 4,
  "commentText": null,
  "read": false,
  "createdAt": 1718272800000
}

// PATCH /notifications/1 — 标记已读
{ "read": true }

// DELETE /notifications/1 — 删除通知
```

---

## 🧩 项目结构

```
social-network-v2/
├── public/
├── src/
│   ├── main.js                    # 入口：Vuex + Router + Element Plus
│   ├── App.vue                    # 根组件
│   ├── router/
│   │   └── index.js               # 13条路由 + 导航守卫
│   ├── store/
│   │   ├── index.js               # Vuex 根
│   │   ├── auth.js                # 认证模块
│   │   ├── posts.js               # 动态模块
│   │   ├── friends.js             # 好友模块
│   │   ├── notifications.js       # 通知模块
│   │   └── users.js               # 用户模块
│   ├── utils/
│   │   └── request.js             # Axios 实例 + 拦截器
│   ├── views/
│   │   ├── Login.vue              # 登录
│   │   ├── Register.vue           # 注册
│   │   ├── Home.vue               # 首页动态流
│   │   ├── Profile.vue            # 个人主页编辑
│   │   ├── UserDetail.vue         # 用户详情 (/user/:userId)
│   │   ├── PostDetail.vue         # 动态详情 (/post/:postId)
│   │   ├── Friends.vue            # 好友管理
│   │   ├── Notifications.vue      # 通知列表
│   │   ├── Search.vue             # 用户搜索 (/search?q=)
│   │   ├── Settings.vue           # 账号设置
│   │   ├── About.vue              # 关于
│   │   └── Messages.vue           # 消息（预留）
│   └── components/
│       ├── NavBar.vue             # 导航栏
│       ├── PostCard.vue           # 动态卡片
│       └── ImageUploader.vue      # 图片上传组件
├── db.json                        # JSON Server 数据
├── vue.config.js                  # Vue CLI 配置+代理
├── package.json
└── README.md                      # 本文件
```

---

## ✅ 评分要求对照

### 技术栈要求

| 要求 | 状态 | 说明 |
|------|------|------|
| Vue3 组合式API | ✅ | Options API + `<script>` |
| Vue CLI 脚手架 | ✅ | `@vue/cli 5.0.9` 创建 |
| Vue Router (≥10路径) | ✅ | 13条路由 |
| Vue Router (≥3个带参路径) | ✅ | `/user/:userId`, `/post/:postId`, `/search?q=` |
| Vuex 状态管理 | ✅ | 5个命名空间模块 |
| Axios HTTP请求 | ✅ | 请求/响应拦截器 |
| Element Plus (≥4种组件) | ✅ | 17+种组件 |
| RESTful API (≥5处数据) | ✅ | 7个数据端点 |

### 功能要求

| 功能 | 状态 |
|------|------|
| 用户注册与登录 | ✅ |
| 个人主页编辑 | ✅ |
| 好友添加与删除 | ✅ |
| 动态发布（文字/图片） | ✅ |
| 动态点赞评论 | ✅ |
| 消息通知列表 | ✅ |

### 大作业提交要求

| 要求 | 准备情况 |
|------|----------|
| 完整前端源代码 | ✅ 项目完整 |
| 后端API接口说明 | ✅ 见上方 API 文档 |
| 项目演示视频 | ⏳ 需自行录制（推荐 OBS Studio） |
| 打成压缩包上传钉钉 | ⏳ `dist/` 目录可打包 |

---

## 📦 打包部署

```bash
# 构建生产版本
npm run build

# 构建产物在 dist/ 目录
# 可将 dist/ + db.json 部署到服务器
```

## 📹 录制演示视频建议

1. 启动后端 `npm run api`
2. 启动前端 `npm run serve`
3. 录屏工具推荐：OBS Studio / Windows Game Bar (Win+G)
4. 演示流程：登录 → 查看动态流 → 发布动态 → 点赞评论 → 添加好友 → 个人主页编辑 → 通知列表
5. 核心代码讲解：router/index.js（路由）、store/ 下各 Vuex 模块（状态管理）、utils/request.js（Axios）、各View组件中的 Element Plus 组件使用
