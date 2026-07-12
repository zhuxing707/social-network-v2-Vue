# 校园社交网络平台 — Vue 3 全栈

基于 Vue 3 的校园社交平台，支持用户注册登录、动态发布、好友管理、实时通知等完整社交功能。

## 技术栈

- **前端框架**：Vue 3（Composition API）
- **状态管理**：Vuex
- **路由**：Vue Router（13个页面，含动态路由）
- **UI 组件**：Element Plus
- **HTTP 客户端**：Axios（拦截器封装）
- **Mock 后端**：JSON Server

## 功能

- 用户注册 / 登录（路由守卫鉴权）
- 动态发布（文字 + 图片）
- 点赞、评论、好友管理
- 通知列表
- 用户搜索（动态路由 /search?q=）
- 个人主页（/user/:userId）
- 帖子详情（/post/:postId）

## 本地运行

```bash
# 安装依赖
npm install

# 启动 Mock API 后端（终端1）
npm run api
# 或: npx json-server --watch db.json --port 3001

# 启动前端开发服务器（终端2）
npm run serve
# 访问 http://localhost:3000

# 生产构建
npm run build
# 构建产物在 dist/ 目录
```

## 项目结构

```
├── src/
│   ├── views/          # 页面组件
│   ├── store/          # Vuex 状态管理
│   ├── router/         # 路由配置
│   ├── utils/          # 工具函数
│   └── components/     # 公共组件
├── public/             # 静态资源
├── db.json             # JSON Server 数据
└── dist/               # 构建产物
```
