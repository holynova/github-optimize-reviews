# card-3d-depth-lab UI/UX 分析报告

> 项目地址: https://github.com/holynova/card-3d-depth-lab
> 技术栈: HTML + CSS + JavaScript, Vite 构建
> 代码比例: CSS 65.2% / JS 33.8% / HTML 1.0%

基于纯 DOM/CSS 的 3D 卡片视差效果原型，利用不同 `translateZ` 深度图层结合指针驱动的 `translate3d` 产生视差 3D 错觉。12 个可控图层，通过 `data-depth` 属性标记深度，`--mx`/`--my` CSS 变量驱动交互状态。支持容器查询单位 `cqw` 自适应缩放，有 `prefers-reduced-motion` 适配。

## 问题与修复

### 布局

**P0 — 画廊三张卡片等宽并排无视觉层次。** 改为错落网格布局，移动端改为水平滑动画廊；hover 一张时其他卡片缩小/降亮，增加卡片入场交错动画。

**P2 — 调试面板 `position: fixed` 悬浮右上角，直接暴露给用户。** 隐藏到折叠侧边栏，增加"开发者模式"开关。

**P1 — 无页面标题/描述/交互引导，用户不知道可以 hover 和双击。** 添加简洁标题，首次进入显示交互引导提示（"移动鼠标 / 双击翻转"）。

### 视觉

**P1 — 背景是 `blur(30px)` 的多层 radial-gradient，大面积显示时模糊且缺乏质感。** 改用微妙网格/噪点纹理，背景色随指针位置微移。

**P1 — Foil 光效（金属光泽）默认关闭（`defaultOn: false`），是最有视觉冲击力的效果。** 默认开启 foil 光效，与指针位置深度绑定实现"光照跟随"。

**P2 — Sparkle 效果是 4 个 5px 静态白色圆点，无动画。** 增加 opacity + scale 闪烁动画，随指针移动产生拖尾，改用 SVG 星形。

**P1 — 卡片阴影是静态的，倾斜时不变化。** 阴影偏移量随 `--mx`/`--my` 动态计算，模糊半径随倾斜角度变化。

### 交互

**P1 — 移动端触摸无惯性释放和触摸反馈。** pointer up 后增加弹性回弹动画（spring physics），触摸时 scale 1.02-1.05，用上下滑动替代双击翻转。

**P1 — 所有过渡统一 `ease-out` 130-140ms，缺乏弹性感。** 不同图层用不同过渡时长（近层快、远层慢），回弹用自定义贝塞尔曲线或 JS 物理模拟。

**P2 — 完全没有键盘支持：无法 Tab 聚焦、方向键控制倾斜、Enter 翻转。** 卡片加 `tabindex="0"`，方向键控制倾斜，Enter 翻转。

### 代码

**P2 — 整页 HTML 通过 JS 模板字符串生成（`app.innerHTML`）。** 模板移到 HTML 的 `<template>` 标签中，或封装为 Web Components。

**P2 — 代码引用 `./assets/alpine-card-art.png` 等图片，仓库中无 assets 目录。** 提供 SVG 占位图或 CSS 渐变替代，增加加载失败 fallback。

## 优先级汇总

| 优先级 | 改进项 |
|--------|--------|
| P0 | 画廊布局优化（错落网格 + 卡片联动） |
| P1 | Foil 光效默认启用、动态阴影、弹性回弹动画、过渡曲线、交互引导 |
| P2 | Sparkle 动画、键盘支持、背景质感、调试面板隐藏、代码重构 |
| P3 | 模板重构、图片 fallback |

## Demo 文件

| 文件 | 内容 |
|------|------|
| [demo1-layout.html](./demo1-layout.html) | 错落网格布局、聚焦模式、入场动画、卡片联动 |
| [demo2-visual.html](./demo2-visual.html) | 动态光影、Foil 光效、Sparkle 动画、背景质感 |
| [demo3-interaction.html](./demo3-interaction.html) | 弹性物理回弹、键盘支持、触摸手势、交互引导 |
