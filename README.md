# RateMySupervisor

一个面向导师评价与研究生访谈的轻量展示平台，适合本地查看、编辑和展示高校导师/研究生体验数据。

## 项目简介

本项目包含两个核心功能：

- **导师评价页面**：按学校类别、学校、院系、导师逐级筛选，或直接搜索导师姓名，查看评分与评价内容。
- **研究生访谈页面**：展示访谈列表，点击标题查看访谈全文，并支持收缩/展开长文本。

项目目前使用静态前端页面展示数据，适合本地运行和快速迭代。

## 目录结构

- `data/`
  - `urfire.json`：原始抓取数据源。
  - `comments_data.json`、`comments_data1.json`：标准化后用于前端的数据源。
- `html/`
  - `index.html`：首页，提供“导师评价”和“研究生访谈”入口。
  - `review.html`：导师评价检索页面。
  - `interview.html`：访谈列表与详情页面。
  - `interviews.js`：访谈数据源文件。
  - `data.js`、`data1.js`：前端导师评价数据脚本。
- `server.py`：本地后端服务器，用于支持访谈保存和读取接口。
- `src/`
  - `urfire.py`：爬取并转换导师评价数据的脚本。
  - `html_render.py`：将 JSON 数据转换为前端可加载的 JS 数据文件。

## 快速启动

### 推荐方式：运行本地服务器

在项目根目录执行：

```bash
python server.py
```

然后访问：

```text
http://127.0.0.1:8000/html/index.html
```

### 备用方式：直接打开静态页面

也可以直接打开 `html/index.html`，但此方式仅支持静态展示，部分保存/加载功能需要后端服务器才能正常工作。

## 数据编辑说明

### 访谈数据

访谈内容存放在 `html/interviews.js`，直接编辑该文件中的 `interviews` 数组即可新增或修改访谈。

推荐使用结构化字段：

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

### 导师评价数据

导师评价数据在 `html/data.js` 和 `html/data1.js` 中加载，数据来源于 `data/comments_data.json` / `data/comments_data1.json`。

如果你要更新评价数据，建议先在 `data/` 下编辑 JSON 文件，再使用 `src/html_render.py` 生成前端数据脚本。

## 主要页面说明

- `html/index.html`：首页入口，包含导师评价和访谈两大功能。
- `html/review.html`：导师评价查询页面，支持筛选和搜索。
- `html/interview.html`：访谈展示页面，支持列表查看、详情展示和全文展开。

## 其他说明

- 本项目适合本地开发和演示，不依赖复杂后端。
- 通过 `server.py` 运行可以支持保存访谈数据、读取本地保存结果。
- 如果要上线或部署，可进一步扩展后端接口、用户权限和持久化存储。

---

感谢使用 `RateMySupervisor`，欢迎继续补充数据、优化页面和完善功能。
