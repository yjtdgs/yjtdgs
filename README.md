# RateMySupervisor

一个面向导师评价与研究生访谈的开源展示平台，包含数据爬取、数据转换和静态页面展示功能。

## 功能简介

- 导师评价页面：按学校类别、学校、院系、导师筛选并查看导师评分与学生评价。
- 访谈页面：展示研究生访谈主题列表，点击标题可以查看详细访谈记录。
- 数据已拆分：访谈数据存放于 `html/interviews.js`，便于后续直接添加新访谈内容。
- 支持离线本地打开，无需复杂后端环境。

## 目录结构

- `data/`
  - `urfire.json`：从导师推荐网抓取的原始导师与评论数据。
  - `comments_data.json`、`comments_data1.json`：已转换为页面展示使用的标准化评论数据。
- `html/`
  - `index.html`：项目首页，提供“导师评价”和“研究生访谈”入口。
  - `review.html`：导师评价检索页面。
  - `interview.html`：研究生访谈列表与详情页面。
  - `interviews.js`：访谈数据源，方便后续补录访谈内容。
  - `data.js` / `data1.js`：页面使用的导师评价数据脚本。
- `src/`
  - `urfire.py`：从 `urfire.com` 抓取导师与评论信息并转换格式的爬虫脚本。
  - `html_render.py`：将 `comments_data.json` 转换为前端可直接加载的 `html/data.js`。

## 如何打开

### 直接打开

1. 进入 `html/` 目录
2. 双击打开 `index.html`

### 使用本地服务器（推荐）

1. 在项目根目录打开终端
2. 运行：
   ```bash
   python -m http.server 8000
   ```
3. 浏览器访问：
   ```text
   http://127.0.0.1:8000/html/index.html
   ```

## 访谈内容如何添加

当前访谈数据存放在 `html/interviews.js`：

- 直接编辑 `interviews` 数组即可增加新记录
- 每条记录包含 `id`, `title`, `interviewee`, `major`, `date`, `tags`, `content` 等字段

示例：

```js
{
  id: 4,
  title: '访谈标题',
  interviewee: '小张',
  major: '计算机科学',
  date: '2026-08-01',
  tags: ['导师', '科研', '生活'],
  content: [
    '第一段内容。',
    '第二段内容。'
  ]
}
```

## 说明

- 现在访问 `html/index.html` 将进入项目首页；选择“导师评价”可进入 `html/review.html`；选择“研究生访谈”可进入 `html/interview.html`。
- 访谈详情页支持较长内容的收缩展示，点击“展开全文”可查看完整文本。

## 后续扩展

- 如需进一步改为 `JSON` 数据源或后端接口接口加载，可继续扩展 `interview.html` 和 `html/interviews.js`。
- 也可将访谈数据迁移到 `html/interviews.json`，然后用前端 `fetch` 加载。

---

**祝你项目开发顺利！**
