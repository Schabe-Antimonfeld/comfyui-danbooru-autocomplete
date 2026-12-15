# ComfyUI Danbooru Autocomplete

![Status](https://img.shields.io/badge/status-active-brightgreen)
[![tests](https://github.com/Schabe-Antimonfeld/comfyui-danbooru-autocomplete/actions/workflows/tests.yml/badge.svg)](https://github.com/Schabe-Antimonfeld/comfyui-danbooru-autocomplete/actions/workflows/tests.yml)
[![codecov](https://codecov.io/gh/Schabe-Antimonfeld/comfyui-danbooru-autocomplete/branch/main/graph/badge.svg)](https://codecov.io/gh/Schabe-Antimonfeld/comfyui-danbooru-autocomplete)
![Python](https://img.shields.io/badge/python-3.12%2B-blue)
![License](https://img.shields.io/github/license/Schabe-Antimonfeld/comfyui-danbooru-autocomplete)
![Stars](https://img.shields.io/github/stars/Schabe-Antimonfeld/comfyui-danbooru-autocomplete)

在 **CLIP 文本编码节点**（CLIPTextEncode）中实现基于 Danbooru 词库的自动补全功能。

## 功能特性

- **实时搜索**：英文输入 2 个字符、中文输入 1 个汉字后自动触发补全
- **中文搜索**：用中文查找英文标签，候选项显示已有译文，选中后只插入英文
- **联网补全**：英文查询优先使用 Danbooru，失败后自动回退本地词库
- 🧭 **代理支持**：支持 HTTP / SOCKS5 代理访问在线 Danbooru
- 🎨 **分类高亮**：不同颜色区分 general / artist / copyright / character / meta 标签
- 📊 **使用频次**：显示每个 tag 的使用次数（K/M 简写）
- ⌨️ **键盘操作**：方向键选择，Enter/Tab 确认，Esc 关闭
- 🖱️ **鼠标点击**：直接点击插入 tag
- ✍️ **智能插入**：自动处理逗号分隔，不破坏已有内容
- 🚀 **轻量快速**：服务端过滤，前端零依赖

## 安装步骤

### 1. 复制插件

将仓库克隆到本地
```
git clone https://github.com/Schabe-Antimonfeld/comfyui-danbooru-autocomplete.git
```

将整个 `comfyui-danbooru-autocomplete` 文件夹复制到 ComfyUI 的自定义节点目录：

### 2. 重启 ComfyUI

重启后打开任意包含 `CLIPTextEncode` 节点的工作流，在文本框中输入即可看到补全。

## 使用方式

1. 在 CLIP 文本编码节点的文本框中输入 tag（英文至少 2 个字符，中文至少 1 个汉字）
2. 下拉菜单自动出现，显示匹配的 Danbooru tag
3. 使用 **↑↓** 方向键或鼠标选择
4. 按 **Enter** 或 **Tab** 插入选中 tag
5. 按 **Esc** 关闭下拉菜单

## 支持的节点

- `CLIPTextEncode`（标准 CLIP 文本编码）
- `CLIPTextEncodeSDXL`（SDXL 版本）
- `CLIPTextEncodeSDXLRefiner`（SDXL Refiner）
- 所有包含多行文本框的节点（通用监听）

## Tag 分类颜色说明

| 颜色 | 分类 |
|------|------|
| 🔵 蓝色 | General（通用） |
| 🟠 橙色 | Artist（画师） |
| 🟣 紫色 | Copyright（版权） |
| 🟢 绿色 | Character（角色） |
| 🔴 红色 | Meta（元数据） |

## 中文搜索与翻译

输入 `长发` 可以找到 `long hair (长发)`，按 Tab 后只插入 `long hair`。使用中文输入法时，选字完成后才触发搜索。含汉字的查询只搜索本地词库，显示 `Local` 属于正常行为。英文在线和本地结果都会按原始标签名查找本地译文。

将 UTF-8 编码的中文词库放到 `data/danbooru_zh.csv`，也可以给已有 CSV 增加 `zh` 列。修改词库后重启 ComfyUI。示例格式如下。

```csv
raw,zh,category,count
long_hair,长发,0,4350743
blue_eyes,蓝眼睛,0,1762765
```

`raw` 保留原始英文标签及下划线。没有译文的标签仍可用英文搜索。插入时插件会将下划线转换为空格，并转义括号。

## 联网与代理配置

在线查询 Danbooru 使用后端接口 `/danbooru-autocomplete/online-tags`。联网开关和代理参数可在 ComfyUI 设置的“自动补全 / 网络”中配置，更改后即时生效。

### 修复联网补全返回 403 后回退本地的问题

如果浏览器能访问 Danbooru，但英文补全总是显示 `Local`，请在 **设置 → 自动补全 → 网络** 中开启“联网补全”，填写自己的 **Danbooru 用户名**，再输入 `blue_eyes` 测试。修改用户名会立即解除失败后的等待状态。

用户名可留空。填写后，插件会将用户名作为查询参数发送给 ComfyUI 后端，后端使用 `Danbooru user <用户名>` 作为请求的 `User-Agent`。这有助于解决部分 403 错误，不提供账号认证。请勿填写密码、Cookie 或 API Key。

### 代理选项

- `proxy_type`：支持 `none(不使用代理)`、`http`、`socks5`、`socks5h`
- `proxy_host`：代理主机地址，例如 `127.0.0.1`
- `proxy_port`：代理端口；留空表示不使用代理（直连）

行为规则：

- `proxy_type` 为 `none`、`proxy_port` 为空、端口非法、或代理类型非法时，自动切换为直连模式
- `socks5/socks5h` 需要 `aiohttp-socks`（已在 `requirements.txt` 中声明）
- 在线请求超时（8 秒）或失败时，前端会自动回退到本地词库查询

推荐场景：

- 无法直接访问 Danbooru：配置 HTTP/SOCKS5 代理
- 仅需本地词库：关闭“联网补全”
- 网络不稳定：保持默认在线优先，插件会自动处理降级

## 常见问题

**Q: 下拉菜单没有出现？**
- 确认 `data/` 内有合法的`.txt` 或 `.csv` 文件存在(正常情况已经内置，各一份)
- 打开浏览器控制台查看是否有报错
- 确认英文输入至少 2 个字符，或中文输入至少 1 个汉字

**Q: 如何添加自定义 tag？**  
在 `data/` 内创建一个新的 `.txt` 或 `.csv` 文件
txt每行格式：`tag_name,category,count`
csv需包含`raw`, `category`, `count`三列, 其余随意
具体格式可参考 `data/` 下的两个文件 [danbooru.txt](./data/danbooru.txt) 与 [danbooru.csv](./data/danbooru.csv)

**Q: 为什么中文搜索没有结果？**

检查本地 CSV 是否包含非空的 `zh` 列，以及 `raw` 是否与英文标签一致。详见[中文搜索与翻译](#中文搜索与翻译)。

**Q: 配了代理但在线搜索仍失败？**
- 检查 ComfyUI 设置中的代理类型、服务器和端口
- 检查 `proxy_type` 是否为 `http` / `socks5` / `socks5h`
- 检查 `proxy_port` 是否为 1~65535 的整数
- 若使用 SOCKS5，确认环境已安装 `aiohttp-socks`

**Q: 如何确认当前是在在线模式还是本地模式？**
- 补全下拉标题会显示 `Danbooru Live`（在线）或 `Local`（本地）
