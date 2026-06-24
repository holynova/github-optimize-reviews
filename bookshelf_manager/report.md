# 书香管家 (Bookshelf Manager) — UI/UX 分析报告

> 技术栈: React + TypeScript + Vite + IndexedDB，纯前端架构，数据 100% 本地存储

用户拍摄物理书架照片，系统通过 Google Gemini API 自动识别书籍信息（书名、作者、简介、封面色调、评分），还原为三维虚拟书架。

## 问题与修复

### 布局

**P1 — 侧边栏固定 280px，笔记本屏幕上占近 1/3 可视区域。** 改为可收起式侧边栏（64px 图标栏），768-1024px 断点自动收起。

**P1 — Dashboard 双栏布局硬编码 `gridTemplateColumns: '1fr 1fr'`，窄屏内容溢出。** 改为 `repeat(auto-fit, minmax(320px, 1fr))`。

**P1 — Library 表格 6 列数据在手机端不可读。** 768px 以下切换为卡片视图，表头 sticky 固定。

### 视觉

**P1 — 书架视图书籍仅以 `coverColor` 纯色矩形 + 竖排书名表示。** 集成 Google Books API 获取真实封面缩略图，hover 弹出封面大图，纯色作为 fallback。

**P1 — 书架隔板仅 `border-bottom: 16px solid var(--shelf-wood)` 单色边框，缺乏木纹质感。** 多层 `linear-gradient` 叠加模拟木纹，`box-shadow` 多层叠加增加厚度感，背景墙面改暖色调渐变。

**P2 — Inter + Outfit 字体组合偏 SaaS 风格，与"书香"主题不搭。** 中文标题改用思源宋体（Noto Serif SC），英文标题搭配 Playfair Display，正文保留无衬线。

**P2 — 主色调 Indigo (226, 96%, 64%) + Slate 灰偏冷。** 主色改暖棕色 hsl(30, 50%, 45%)，强调色用深红 hsl(350, 60%, 40%)，背景用米白 hsl(35, 30%, 96%)。

### 交互

**P1 — 无阅读进度追踪，仅记录 isDigitized 归档状态。** 增加 `readingStatus`（want-to-read/reading/finished）和 `readingProgress`（0-100）字段，书架视图以颜色标记显示状态。

**P1 — 书籍位置完全由 AI 扫描决定，无法手动调整。** 实现书脊拖拽排序（长按进入拖拽模式），支持跨排移动，移动端用 touch 事件。

**P2 — 评分仅为 AI 估算的豆瓣评分，用户无法自评。** 增加用户评分（1-5 星交互式组件），与豆瓣评分并列显示。

**P2 — 无笔记功能。** 为每本书增加 IndexedDB 存储的 Markdown 笔记区域，支持页码标记。

**P2 — 搜索仅支持文本匹配。** 增加搜索高亮、拼音搜索、评分范围筛选（slider）。

**P3 — 书籍详情弹窗封面预览仅 60px 宽。** 增大至 120px，添加分类标签和阅读状态指示。

### 可访问性

**P2 — 书脊缺少 `aria-label`，弹窗缺少焦点陷阱和 ESC 关闭。** 补充 ARIA 标注，弹窗增加 focus trap。

### 性能

**P3 — 100+ 书籍时书架渲染可能卡顿。** 虚拟滚动 + 图片懒加载。

## Demo 文件

| 文件 | 内容 |
|------|------|
| [demo1-layout.html](./demo1-layout.html) | 书架封面网格、阅读状态筛选、搜索排序、详情弹窗 |
| [demo2-visual.html](./demo2-visual.html) | 暖色木纹书架、hover 动效、阅读进度条、衬线字体 |
| [demo3-interaction.html](./demo3-interaction.html) | 拖拽整理、进度滑块、星级评分、读书笔记、统计仪表盘 |
