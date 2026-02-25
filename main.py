import os
import shutil
import argparse
from pathlib import Path

# 支持的视频和图片文件扩展名
VIDEO_EXTENSIONS = {'.mp4', '.avi', '.mov', '.wmv', '.flv', '.mkv', '.webm', '.mts', '.m2t', '.ts', '.m4v', '.aac'}
IMAGE_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp'}

def copy_folder_structure(source_dir, dest_dir):
    """复制文件夹结构，但不复制文件"""
    for root, dirs, files in os.walk(source_dir):
        # 计算相对路径
        rel_path = os.path.relpath(root, source_dir)
        if rel_path == '.':
            rel_path = ''
        # 创建目标目录
        target_dir = os.path.join(dest_dir, rel_path)
        os.makedirs(target_dir, exist_ok=True)

def classify_and_copy_files(source_dir, video_dest, image_dest, delete_original=False):
    """识别并分类视频和图片文件到对应目录"""
    for root, dirs, files in os.walk(source_dir):
        # 计算相对路径
        rel_path = os.path.relpath(root, source_dir)
        if rel_path == '.':
            rel_path = ''
        
        for file in files:
            # 获取文件扩展名
            ext = os.path.splitext(file)[1].lower()
            
            # 根据扩展名分类文件
            if ext in VIDEO_EXTENSIONS:
                # 视频文件复制到视频目录
                src_file = os.path.join(root, file)
                dest_file = os.path.join(video_dest, rel_path, file)
                os.makedirs(os.path.dirname(dest_file), exist_ok=True)
                shutil.copy2(src_file, dest_file)
                print(f"Copied video: {src_file} -> {dest_file}")
                if delete_original:
                    os.remove(src_file)
                    print(f"Deleted original: {src_file}")
            elif ext in IMAGE_EXTENSIONS:
                # 图片文件复制到图片目录
                src_file = os.path.join(root, file)
                dest_file = os.path.join(image_dest, rel_path, file)
                os.makedirs(os.path.dirname(dest_file), exist_ok=True)
                shutil.copy2(src_file, dest_file)
                print(f"Copied image: {src_file} -> {dest_file}")
                if delete_original:
                    os.remove(src_file)
                    print(f"Deleted original: {src_file}")

def delete_empty_folders(directory):
    """删除目录中的空文件夹"""
    for root, dirs, files in os.walk(directory, topdown=False):
        for dir_name in dirs:
            dir_path = os.path.join(root, dir_name)
            if not os.listdir(dir_path):
                os.rmdir(dir_path)
                print(f"Deleted empty folder: {dir_path}")

def main():
    """主函数"""
    parser = argparse.ArgumentParser(description='复制文件夹树并分类视频和图片文件')
    parser.add_argument('source_dir', help='源文件夹路径')
    parser.add_argument('--video_dir', default='video_copy', help='视频文件复制目录（默认：video_copy）')
    parser.add_argument('--image_dir', default='image_copy', help='图片文件复制目录（默认：image_copy）')
    parser.add_argument('--delete', action='store_true', help='复制后删除原文件')
    parser.add_argument('--delete-empty', action='store_true', help='删除输出目录中的空文件夹')
    
    args = parser.parse_args()
    
    source_dir = args.source_dir
    video_dir = args.video_dir
    image_dir = args.image_dir
    delete_original = args.delete
    delete_empty = args.delete_empty
    
    # 验证源目录是否存在
    if not os.path.exists(source_dir):
        print(f"错误：源目录 '{source_dir}' 不存在！")
        return
    
    # 确保目标目录不存在，避免覆盖
    if os.path.exists(video_dir):
        print(f"错误：视频目录 '{video_dir}' 已存在！")
        return
    if os.path.exists(image_dir):
        print(f"错误：图片目录 '{image_dir}' 已存在！")
        return
    
    print(f"开始处理源目录：{source_dir}")
    print(f"视频文件将复制到：{video_dir}")
    print(f"图片文件将复制到：{image_dir}")
    
    # 复制文件夹结构到两个目标目录
    print("\n复制文件夹结构...")
    copy_folder_structure(source_dir, video_dir)
    copy_folder_structure(source_dir, image_dir)
    print("文件夹结构复制完成！")
    
    # 分类并复制文件
    print("\n分类并复制文件...")
    classify_and_copy_files(source_dir, video_dir, image_dir, delete_original)
    
    # 删除空文件夹
    if delete_empty:
        print("\n删除空文件夹...")
        delete_empty_folders(video_dir)
        delete_empty_folders(image_dir)
    
    print("\n文件分类和复制完成！")

if __name__ == '__main__':
    main()