# 百宝箱 · 官方介绍站点

这是 [百宝箱](https://gitee.com/zhuliangxuan/waypoint-data/releases) 的官方介绍主页，托管于 GitHub Pages：
<https://zhuliangxuan.github.io/>

纯静态 HTML，站点运行无任何构建步骤 / 外部依赖，国内访问无压力。`scripts/` 里的 Python 脚本仅发版同步版本数据时用，不影响站点运行。

## 目录结构

```
index.html            # 主页（样式与脚本全部内嵌）
tools.html            # 全部工具总览页（分类 + 搜索 + 平台标识 + 悬浮介绍）
changelog.html        # 更新记录页（按版本倒序展示）
404.html              # 404 页（5 秒自动跳回首页）
assets/
├── favicon.svg       # 应用图标（来自百宝箱安装包）
├── qq-group.jpg      # QQ 群「百宝箱反馈群」二维码（群号 1079520872）
└── gzh.jpg           # 公众号「阿哲君极客世界」二维码
versions/
├── 0.5.30.txt        # 一版一文件：文件名 = 版本号
├── ...               # 共 59 个版本（0.4.0 ~ 0.5.30）
└── 0.4.0.txt         # txt 首行「发布时间：YYYY-MM-DD」，其后为逐条更新说明
scripts/
└── sync_changelog.py # 发版时用：把 versions/*.txt 重建为 changelog.html 的内嵌快照
```

## 如何更新

| 要改什么 | 改哪里 |
|---|---|
| 新增版本更新记录 | ① 拷 `<版本>.txt` 进 `versions/`（**首行 `发布时间：YYYY-MM-DD`**，其余每行一条更新）；② 跑 `python scripts/sync_changelog.py` 重建 `changelog.html` 的内嵌快照；③ 一起提交推送。**用 waypoint 的 `scripts/release-dashboard.py` 发版时，①②会自动完成并随版本文件一起提交推送，无需手动操作。** 未发版的版本不要拷入。内嵌快照保证首屏一次显示到位、离线可用；不跑脚本页面仍会通过 GitHub API 异步补新版本，但会先显示旧版再刷新一次 |
| 版本号 / 下载链接 | 主页已从 `waypoint-data` 的 `update.json` 动态读取，一般无需手改 |
| QQ 群二维码 | 替换 `assets/qq-group.jpg`（建议宽度 ≤700px、≤100KB） |
| 公众号二维码 | 替换 `assets/gzh.jpg` |
| 工具列表 / 分类 / 介绍 | 编辑 `tools.html` 内的 `DATA` 数组（来源：WayPoint `frontend/src/views/tools/registry.ts`；`p` 为 `wa`/`w`/`a` 平台标识） |
| 介绍文案 / 功能 / 技巧 | 直接编辑 `index.html` 对应 section |

改完 push 到 `master` 分支，GitHub Pages 会自动部署（无需 Actions workflow，仓库根目录已有 `.nojekyll`，静态文件原样发布）。通常 1～3 分钟生效；如看到旧页面，Ctrl+F5 强刷或地址后加 `?t=时间戳`。
