# ComfyUI Danbooru Autocomplete

![Status](https://img.shields.io/badge/status-active-brightgreen)
[![tests](https://github.com/Schabe-Antimonfeld/comfyui-danbooru-autocomplete/actions/workflows/tests.yml/badge.svg)](https://github.com/Schabe-Antimonfeld/comfyui-danbooru-autocomplete/actions/workflows/tests.yml)
[![codecov](https://codecov.io/gh/Schabe-Antimonfeld/comfyui-danbooru-autocomplete/branch/main/graph/badge.svg)](https://codecov.io/gh/Schabe-Antimonfeld/comfyui-danbooru-autocomplete)
![Python](https://img.shields.io/badge/python-3.12%2B-blue)
![License](https://img.shields.io/github/license/Schabe-Antimonfeld/comfyui-danbooru-autocomplete)
![Stars](https://img.shields.io/github/stars/Schabe-Antimonfeld/comfyui-danbooru-autocomplete)

在 ComfyUI 的提示词输入框中搜索 Danbooru 标签，支持英文联网补全和中文离线搜索。

## 功能特性

- **双语补全**　输入英文或中文查找标签，候选项显示已有译文，选中后只插入英文。
- **在线与本地搜索**　英文查询优先使用 Danbooru，失败时自动回退到本地词库。支持 HTTP 和 SOCKS5 代理。
- **分类与频次**　候选项按类别着色，使用次数以 `K`（千）和 `M`（百万）简写显示。
- **提示词插入**　支持键盘和鼠标操作，自动处理逗号、空格和括号转义。

## 安装

在 `ComfyUI/custom_nodes/` 目录中打开终端，运行以下命令。

```sh
git clone https://github.com/Schabe-Antimonfeld/comfyui-danbooru-autocomplete.git
```

也可以将完整的 `comfyui-danbooru-autocomplete` 文件夹复制到该目录。安装后重启 ComfyUI。

## 使用方式

打开包含 `CLIPTextEncode`、`CLIPTextEncodeSDXL` 或 `CLIPTextEncodeSDXLRefiner` 的工作流。插件也会尝试识别其他节点的多行提示词输入框。

输入至少 2 个英文字符或 1 个汉字即可打开候选列表。使用中文输入法时，选字完成后才会触发搜索。

| 操作 | 效果 |
| --- | --- |
| `↑` / `↓` | 切换候选项 |
| `Enter` / `Tab` | 插入选中的标签 |
| 单击候选项 | 直接插入该标签 |
| `Esc` | 关闭候选列表 |

### 标签分类

| 颜色 | 分类 | `category` |
| --- | --- | --- |
| 蓝色 | 通用（General） | `0` |
| 橙色 | 画师（Artist） | `1` |
| 紫色 | 版权（Copyright） | `3` |
| 绿色 | 角色（Character） | `4` |
| 红色 | 元数据（Meta） | `5` |

## 中文搜索与翻译

输入 `长发`，选中 `long hair (长发)` 并按 `Tab`，提示词中只会插入 `long hair`。含汉字的查询仅搜索本地词库。英文查询无论在线还是离线，都会按原始标签名查找本地译文。

### 内置中文词库

插件已内置 [danbooru_zh.csv](./data/danbooru_zh.csv)，安装后即可离线搜索中文，无需另行下载词库。更新插件后请重启 ComfyUI，以便重新加载译文。

中文译文全部来自 [ffdkj/ffdkj-Danbooru_Tag-Chinese-English-Translation-Table](https://github.com/ffdkj/ffdkj-Danbooru_Tag-Chinese-English-Translation-Table)。本版使用 [2026-12-15 的数据库快照 `10ceab6`](https://github.com/ffdkj/ffdkj-Danbooru_Tag-Chinese-English-Translation-Table/tree/10ceab655f37c48d89e408861f5bc7a09fbd47f4)，按本地英文词库的 `raw` 精确匹配使用次数 `count >= 100` 的标签，共收录 56,083 条非空译文。未匹配及低频标签保留英文。

译文沿用上游的 [MIT 许可](./data/danbooru_zh.LICENSE.md)。再分发词库或其实质性部分时，请保留上游版权声明和许可全文。

### 自定义 CSV 格式

可在 `data/` 下另建 UTF-8 编码的 `user_tags.csv`，更新后重启 ComfyUI。插件按 CSV 文件名升序加载译文，同一 `raw` 以后加载的非空译文为准。示例格式如下。

```csv
raw,zh,category,count
long_hair,长发,0,4350743
blue_eyes,蓝眼睛,0,1762765
```

`raw` 保留原始英文标签及下划线。没有译文的标签仍可用英文搜索。插入时插件会将下划线转换为空格，并转义括号。

## 联网与代理配置

打开 **设置 → 自动补全 → 网络**。更改设置后，下一次查询即可使用新配置。

| 设置项 | 默认值 | 说明 |
| --- | --- | --- |
| 联网补全 | 开启 | 关闭后仅搜索本地词库 |
| 代理类型 | `none` | `none` 表示直连，也可选择 `http`、`socks5` 或 `socks5h` |
| 代理服务器 | `127.0.0.1` | 填写 ComfyUI 后端可访问的代理主机地址 |
| 代理端口 | `7890` | 有效范围为 `1` 至 `65535`，留空或填写无效端口时直连 |

在线查询通过 ComfyUI 后端接口 `/danbooru-autocomplete/online-tags` 发出。请求失败或超时（8 秒）时，插件会回退到本地词库。连续失败 3 次后，插件会暂停在线查询 60 秒。

## 常见问题（FAQ）

### 如何配置 Danbooru 用户名？遇到 403 怎么办？

如果浏览器可以访问 Danbooru，但英文补全返回 403 或一直显示 `Local`，可以尝试以下步骤。

1. 打开 **设置 → 自动补全 → 网络**，开启 **联网补全**。
2. 在 **Danbooru 用户名** 中填写自己的用户名。
3. 填写后建议**彻底重启 ComfyUI**。先停止后端服务，再重新启动 ComfyUI 并刷新浏览器页面。仅刷新页面不会重启后端。
4. 在提示词框输入 `blue_eyes`，检查候选列表标题是否显示 `Danbooru Live`。

用户名可留空。填写后，插件会通过查询参数将用户名发送到 ComfyUI 后端，后端使用 `Danbooru user <用户名>` 作为请求的 `User-Agent`。这可以解决部分 403 错误。该字段仅用于标识请求，**请勿填写密码、Cookie 或 API Key**。

### 如何判断当前查询是否联网？

候选列表标题中的 `Danbooru Live` 表示在线结果，`Local` 表示本地结果。

### 为什么开启联网补全后，中文搜索仍显示 `Local`？

**中文搜索只使用本地词库。** 只要输入中含有汉字，插件就会在本地匹配中文译文，不会向 Danbooru 发送查询。此时显示 `Local` 属于正常行为。要测试联网补全，请输入英文标签，例如 `blue_eyes`。

### 配置代理后仍然无法联网怎么办？

检查[联网与代理配置](#联网与代理配置)中的代理类型、服务器和端口是否与代理软件一致。使用 `socks5` 或 `socks5h` 时，还需确认 ComfyUI 的 Python 环境已安装 [requirements.txt](./requirements.txt) 中的 `aiohttp-socks`。

### 为什么没有出现候选列表？

确认输入了至少 2 个英文字符或 1 个汉字，检查 `data/` 目录中是否有可用的 `.txt` 或 `.csv` 词库。如果仍未出现，请查看浏览器控制台中的错误信息。

### 如何添加自定义标签？

在 `data/` 目录中新建词库文件，保存后重启 ComfyUI。

- [TXT 示例](./data/danbooru.txt)每行使用 `tag_name,category,count` 格式。
- [CSV 示例](./data/danbooru.csv)包含 `raw`、`category` 和 `count` 三列。需要中文搜索时，按[自定义 CSV 格式](#自定义-csv-格式)添加 `zh` 列。

### 为什么中文搜索没有结果？

部分标签暂无译文，可以改用英文搜索。如果使用自定义词库，请确认 `zh` 列有译文，且 `raw` 与原始英文标签一致。
