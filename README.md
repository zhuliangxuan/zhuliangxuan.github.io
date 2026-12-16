# 百宝箱 · 官方介绍站点

这是 [百宝箱](https://gitee.com/zhuliangxuan/waypoint-data/releases) 的官方介绍主页，托管于 GitHub Pages：
<https://zhuliangxuan.github.io/>

纯静态 HTML，无任何构建步骤 / 外部依赖，国内访问无压力。

## 目录结构

```
index.html            # 主页（样式与脚本全部内嵌）
changelog.html        # 更新记录页（按版本倒序展示）
404.html              # 404 页（5 秒自动跳回首页）
assets/
├── favicon.svg       # 应用图标（来自百宝箱安装包）
├── qq-group.jpg      # QQ 群「百宝箱反馈群」二维码（群号 1079520872）
└── gzh.jpg           # 公众号「阿哲君极客世界」二维码
versions/
├── 0.5.28.txt        # 一版一文件：文件名 = 版本号，内容 = 逐条更新说明
├── ...               # 共 52 个版本（0.4.5 ~ 0.5.28），每次发版只需新增一个 txt
└── snapshot.js       # 内置基线快照（离线 / API 不可达时兜底）
```

## 如何更新

| 要改什么 | 改哪里 |
|---|---|
| 新增版本更新记录 | 把 `waypoint/更新说明/<版本>.txt` 拷进 `versions/`（页面通过 GitHub API 自动发现）；未发版的新版本不要拷入 |
| 版本号 / 下载链接 | 主页已从 `waypoint-data` 的 `update.json` 动态读取，一般无需手改 |
| QQ 群二维码 | 替换 `assets/qq-group.jpg`（建议宽度 ≤700px、≤100KB） |
| 公众号二维码 | 替换 `assets/gzh.jpg` |
| 介绍文案 / 功能 / 技巧 | 直接编辑 `index.html` 对应 section |

改完 push 到 `master` 分支，GitHub Pages 会自动部署（无需 Actions workflow，仓库根目录已有 `.nojekyll`，静态文件原样发布）。通常 1～3 分钟生效；如看到旧页面，Ctrl+F5 强刷或地址后加 `?t=时间戳`。
