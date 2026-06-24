# Ask All AI — UI/UX 分析报告

> 项目地址: https://github.com/holynova/ask_all_ai
> 在线预览: https://holynova.github.io/ask_all_ai/
> 技术栈: 原生 HTML/CSS/JS + Node.js (server.js) + OpenCLI

Ask All AI 是本地 Web 大模型对比客户端，支持并发向 ChatGPT、Gemini、Grok 和 DeepSeek 提问并流式对比结果。`index.html` 单文件 2142 行，`server.js` 698 行，无第三方前端依赖。

## 现有优点

- 零依赖前端，SSE 流式推送体验流畅
- 双视图模式（并排对比 + 标签页对比）
- 自研 Markdown 解析器 + highlight.js 代码高亮
- 键盘快捷键：Cmd/Ctrl+Enter 发送，Cmd+K 聚焦输入框
- 环境诊断面板集成登录检查和版本升级

## 问题与修复

**P0 — 输入后立即清空输入框，用户无法确认发送内容。** 保留输入内容直到收到服务器响应确认。

**P0 — 四个 AI 模型卡片视觉无差异，全是相同样式。** 为每个模型分配品牌色：ChatGPT #10a37f、Gemini #4285f4、Grok #1d9bf0、DeepSeek #4f46e5，应用于卡片边框/accent。

**P0 — 无回答内容操作：不能复制全文、无导出。** 每个回答卡片顶部添加操作栏：复制全文、导出 Markdown。

**P1 — 4 列等宽网格在 1360px 下每列仅 330px，回答显示空间不足。** 默认 2 列对比布局，提供"全览"按钮切换 4 列模式。

**P1 — 耗时信息仅显示总耗时，缺少首字延迟(TTFT)等对比指标。** 添加 TTFT、总耗时、字符/秒三项指标。

**P1 — 界面过于朴素，缺少 AI 工具的视觉质感。** 引入深蓝到紫色渐变色系，标题区域使用渐变背景，加载状态添加骨架屏。

**P1 — 取消操作仅 badge 变为"已取消"，无反馈。** 全局 Toast 通知系统（成功/错误/警告）。

**P2 — 单文件 2142 行，CSS/HTML/JS 全部内嵌。** 拆分为独立的 CSS/JS 模块文件。

**P2 — 无提问历史侧栏，多轮提问后无法回溯。** 添加可折叠的左侧历史记录侧栏。

**P2 — 错误信息直接显示 stderr 原始输出。** 分类翻译错误信息，提供解决建议。

**P3 — 标签页切换无过渡动画。** 添加淡入淡出过渡。

## Demo 文件

| 文件 | 内容 |
|------|------|
| [demo1-layout.html](./demo1-layout.html) | 2列/4列切换、输入区域优化、回答摘要栏 |
| [demo2-visual.html](./demo2-visual.html) | 渐变背景、模型品牌色、骨架屏加载 |
| [demo3-interaction.html](./demo3-interaction.html) | Toast 通知、操作工具栏、历史侧栏 |

## 优先级汇总

| 优先级 | 改进项 |
|--------|--------|
| P0 | 模型品牌色、输入保留、回答操作栏 |
| P1 | 布局优化(2列默认)、计时指标、视觉升级、Toast |
| P2 | 代码拆分、历史侧栏、错误信息 |
| P3 | 过渡动画、拖拽列宽 |
