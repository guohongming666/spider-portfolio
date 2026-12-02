# 公共配置模块 - 统一视频处理目录
import os
import re

BASE_DIR = "视频处理"
ORIGINAL_VIDEO_DIR = os.path.join(BASE_DIR, "01_原视频")
AUDIO_DIR = os.path.join(BASE_DIR, "02_音频")
FRAMES_DIR = os.path.join(BASE_DIR, "03_抽帧图片")
AIGC_VIDEO_DIR = os.path.join(BASE_DIR, "04_AIGC视频片段")
FINAL_VIDEO_DIR = os.path.join(BASE_DIR, "05_最终视频")

def init_dirs():
    """创建全部处理目录"""
    for path in [ORIGINAL_VIDEO_DIR, AUDIO_DIR, FRAMES_DIR, AIGC_VIDEO_DIR]:
        os.makedirs(path, exist_ok=True)

def get_raw_av_dir(video_name=None, date_str=None):
    """原视频目录"""
    init_dirs()
    return ORIGINAL_VIDEO_DIR

def get_frames_dir(video_name=None, date_str=None):
    """抽帧图片目录"""
    init_dirs()
    return FRAMES_DIR

def get_generated_dir(video_name=None, date_str=None):
    """AIGC生成的视频片段目录"""
    init_dirs()
    return AIGC_VIDEO_DIR

def get_final_dir(video_name=None):
    """最终拼接视频目录"""
    init_dirs()
    return ""

def clean_filename(name):
    """清理文件名中的非法字符"""
    if not name:
        return ""
    name = re.sub(r'[\\/:*?"<>|]', '_', name)
    return re.sub(r'\s+', ' ', name).strip()

def natural_sort_key(filepath):
    """自然排序：1、2、3、10，而不是1、10、2、3"""
    name = os.path.basename(filepath)
    return [int(part) if part.isdigit() else part.lower() for part in re.split(r'(\d+)', name)]

init_dirs()
