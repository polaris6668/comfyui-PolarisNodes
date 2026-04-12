import os
import shutil
import time
import numpy as np
from PIL import Image


class SaveFileToPath:
    """将文件/图像保存到指定目录，兼容各种输出类型"""

    VIDEO_EXTS = {".mp4", ".webm", ".mov", ".mkv", ".avi", ".gif"}

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "save_dir": ("STRING", {"default": "D:\\output", "multiline": False,
                                        "tooltip": "文件保存目录的绝对路径"}),
                "filename_prefix": ("STRING", {"default": "", "multiline": False,
                                                "tooltip": "文件名前缀。留空则保留原文件名"}),
                "move": ("BOOLEAN", {"default": False,
                                     "tooltip": "True=移动文件（原位置不留副本），False=复制文件"}),
            },
            "optional": {
                "video": ("VIDEO",),
                "vhs_filenames": ("VHS_FILENAMES",),
                "file_path": ("STRING", {"default": "",
                                         "tooltip": "源文件路径字符串"}),
                "image": ("IMAGE",),
            }
        }

    RETURN_TYPES = ("STRING",)
    RETURN_NAMES = ("saved_path",)
    FUNCTION = "save_file"
    CATEGORY = "Polaris"
    OUTPUT_NODE = True
    DESCRIPTION = "将文件/图像保存到指定目录。支持 VHS_FILENAMES、文件路径、IMAGE 图像"

    def save_file(self, save_dir, filename_prefix, move, video=None, vhs_filenames=None, file_path="", image=None):
        save_dir = save_dir.strip()
        os.makedirs(save_dir, exist_ok=True)

        # 优先级0: VIDEO 类型 → 直接保存视频
        if video is not None:
            if filename_prefix and filename_prefix.strip():
                dest_name = f"{filename_prefix.strip()}.mp4"
            else:
                dest_name = f"video_{int(time.time())}.mp4"
            dest_path = self._resolve_path(save_dir, dest_name)
            try:
                video.save_to(dest_path)
                print(f"[Polaris] 视频已保存: {dest_path}")
            except Exception as e:
                raise Exception(f"视频保存失败: {e}")
            return (dest_path,)

        # 优先级1: IMAGE 张量 → 保存为 PNG
        if image is not None:
            ext = ".png"
            if filename_prefix and filename_prefix.strip():
                dest_name = f"{filename_prefix.strip()}{ext}"
            else:
                dest_name = f"image_{int(time.time())}{ext}"
            dest_path = self._resolve_path(save_dir, dest_name)
            self._save_image(image, dest_path)
            return (dest_path,)

        # 优先级2: VHS_FILENAMES → 优先取视频文件
        source_path = None
        if vhs_filenames is not None:
            file_list = vhs_filenames[1] if len(vhs_filenames) > 1 else []
            # 优先找视频文件（跳过 PNG 缩略图）
            for f in reversed(file_list):
                _, ext = os.path.splitext(f)
                if ext.lower() in self.VIDEO_EXTS:
                    source_path = f
                    break
            # 没找到视频就取最后一个文件
            if not source_path and file_list:
                source_path = file_list[-1]

        # 优先级3: 文件路径字符串
        if not source_path and file_path and file_path.strip():
            source_path = file_path.strip()

        if not source_path or not os.path.isfile(source_path):
            raise Exception(f"源文件不存在: {source_path or '(未提供任何输入)'}")

        # 构造目标文件名：前缀 + 原扩展名
        _, orig_ext = os.path.splitext(source_path)
        if filename_prefix and filename_prefix.strip():
            dest_name = f"{filename_prefix.strip()}{orig_ext}"
        else:
            dest_name = os.path.basename(source_path)

        dest_path = self._resolve_path(save_dir, dest_name)

        if move:
            shutil.move(source_path, dest_path)
            print(f"[Polaris] 文件已移动: {dest_path}")
        else:
            shutil.copy2(source_path, dest_path)
            print(f"[Polaris] 文件已复制: {dest_path}")

        file_size = os.path.getsize(dest_path)
        print(f"[Polaris] 文件大小: {file_size / 1024 / 1024:.1f}MB")

        return (dest_path,)

    def _resolve_path(self, save_dir, dest_name):
        """如果目标已存在，加序号避免覆盖"""
        dest_path = os.path.join(save_dir, dest_name)
        if os.path.exists(dest_path):
            name, ext = os.path.splitext(dest_name)
            counter = 1
            while os.path.exists(os.path.join(save_dir, f"{name}_{counter}{ext}")):
                counter += 1
            dest_path = os.path.join(save_dir, f"{name}_{counter}{ext}")
        return dest_path

    def _save_image(self, image_tensor, dest_path):
        """将 ComfyUI IMAGE 张量保存为 PNG"""
        i = 255.0 * image_tensor[0].cpu().numpy()
        img = Image.fromarray(np.clip(i, 0, 255).astype(np.uint8))
        img.save(dest_path)
        print(f"[Polaris] 图像已保存: {dest_path}")