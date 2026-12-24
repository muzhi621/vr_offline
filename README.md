# 全景VR 离线镜像

原页面：`https://vr.akan.com.cn/h5/app/cgc53hz27ncy/preview?p=...`

## 在线浏览（GitHub Pages）
https://muzhi621.github.io/vr_offline/

## 本地离线浏览
双击 `start_offline.bat`，自动打开 `http://127.0.0.1:8765/h5/app/cgc53hz27ncy/preview?p=...`。

## 目录说明
- `h5/`、`biz/`：前端程序、12 个场景原始高清立方体六面图、音频、Logo/海报/遮罩等全部资源
- `shim.js`、`_api/*.json`：GitHub Pages 纯静态 API 垫片（将原 3 个 POST 接口映射到本地 JSON）
- `offline_server.py`、`start_offline.bat`：本地离线服务与一键启动脚本（直接复用同一份静态资源）
- `manifest.json`、`使用说明.txt`：12 个场景清单与使用说明

全部资源已本地化，无任何外部网络依赖。
