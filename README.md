# AnimeTrace

这是一个gal，动漫人物识别插件，使用[AnimeTrace](https://ai.animedb.cn/)网站上的api

## 食用方法

- `/anime`: 识别动漫人物
- `/gal`: 识别 galgame 角色
- `/nh`: 识别 nh 本子

## 更新日志

- 1.1.5: 添加 nh 本子识别，使用 [soutubot](https://soutubot.moe/)
    - Kimi & [ExcitedEven](https://github.com/ExcitedEven/astrbot_plugin_shitu) 开发

## nh 说明

- nh 识别使用 `playwright` + `chromium`，第一次运行会自动执行安装指令。
    - 若没有安装成功，可自行到 AstrBot 根目录，执行 `uv run playwright install chromium` 根据提示安装。
    - 官方的 Docker 环境 **无法安装**。
- nh 相关的 [soutubot.py](soutubot.py) 也可以单独使用