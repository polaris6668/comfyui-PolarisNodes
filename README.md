# ComfyUI PolarisNodes

个人自用的 ComfyUI 自定义节点集合。

## 节点列表

### Save File to Path

将文件/图像保存到指定目录，而不是 ComfyUI 默认的 output 文件夹。

**支持 4 种输入（接任意一个即可）：**

| 输入口 | 类型 | 说明 |
|---|---|---|
| `video` | VIDEO | 接 Seedance 等节点的 VIDEO 输出，直接保存为 MP4 |
| `vhs_filenames` | VHS_FILENAMES | 接 Video Combine (VHS) 的输出，自动提取视频文件 |
| `file_path` | STRING | 接文件路径字符串，如 Seedance 的 video_path 输出 |
| `image` | IMAGE | 接图像输出，保存为 PNG |

**参数：**

| 参数 | 说明 |
|---|---|
| `save_dir` | 文件保存目录的绝对路径 |
| `filename_prefix` | 文件名前缀。留空则保留原文件名 |
| `move` | True=移动文件（原位置不留副本），False=复制文件（默认） |

**特性：**
- 同名文件自动加序号，不会覆盖已有文件
- 兼容 ComfyUI 默认 Save Video 节点的 VIDEO 类型

## 安装

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/polaris6668/comfyui-PolarisNodes.git
```

重启 ComfyUI 即可使用。

## 更新

```bash
cd ComfyUI/custom_nodes/comfyui-PolarisNodes
git pull
```