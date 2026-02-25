import os
import shutil
import tempfile
import subprocess
import sys

# 测试文件内容
TEST_VIDEO_CONTENT = b'Test video file'
TEST_IMAGE_CONTENT = b'Test image file'

# 测试文件列表
TEST_FILES = [
    ('video1.mp4', TEST_VIDEO_CONTENT),
    ('image1.jpg', TEST_IMAGE_CONTENT),
]

def setup_test_environment():
    """设置测试环境"""
    # 创建临时目录作为测试根目录
    test_root = tempfile.mkdtemp()
    source_dir = os.path.join(test_root, 'source')
    
    # 创建源目录结构
    for file_path, content in TEST_FILES:
        full_path = os.path.join(source_dir, file_path)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, 'wb') as f:
            f.write(content)
    
    return test_root, source_dir

def run_test_with_custom_dirs():
    """测试自定义目录功能"""
    print("开始测试自定义目录功能...")
    
    # 设置测试环境
    test_root, source_dir = setup_test_environment()
    print(f"测试环境创建在: {test_root}")
    print(f"源目录: {source_dir}")
    
    # 定义自定义目标目录
    custom_video_dir = os.path.join(test_root, 'my_videos')
    custom_image_dir = os.path.join(test_root, 'my_images')
    
    print(f"自定义视频目录: {custom_video_dir}")
    print(f"自定义图片目录: {custom_image_dir}")
    
    try:
        # 运行主程序
        print("\n运行分类程序...")
        cmd = [sys.executable, 'main.py', source_dir, '--video_dir', custom_video_dir, '--image_dir', custom_image_dir]
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__)))
        
        print("程序输出:")
        print(result.stdout)
        if result.stderr:
            print("错误输出:")
            print(result.stderr)
        
        print(f"返回码: {result.returncode}")
        
        # 验证结果
        print("\n验证结果...")
        
        # 检查自定义视频目录
        print("\n检查自定义视频目录:")
        if os.path.exists(custom_video_dir):
            video_files = os.listdir(custom_video_dir)
            print(f"找到视频文件: {video_files}")
            if 'video1.mp4' in video_files:
                print("✓ 视频文件正确复制到自定义目录")
            else:
                print("✗ 视频文件未复制到自定义目录")
        else:
            print("✗ 自定义视频目录不存在")
        
        # 检查自定义图片目录
        print("\n检查自定义图片目录:")
        if os.path.exists(custom_image_dir):
            image_files = os.listdir(custom_image_dir)
            print(f"找到图片文件: {image_files}")
            if 'image1.jpg' in image_files:
                print("✓ 图片文件正确复制到自定义目录")
            else:
                print("✗ 图片文件未复制到自定义目录")
        else:
            print("✗ 自定义图片目录不存在")
        
        # 检查默认目录是否未创建
        print("\n检查默认目录:")
        default_video_dir = os.path.join(test_root, 'video_copy')
        default_image_dir = os.path.join(test_root, 'image_copy')
        
        if not os.path.exists(default_video_dir):
            print("✓ 默认视频目录未创建（正确）")
        else:
            print("✗ 默认视频目录被创建（错误）")
        
        if not os.path.exists(default_image_dir):
            print("✓ 默认图片目录未创建（正确）")
        else:
            print("✗ 默认图片目录被创建（错误）")
        
        print("\n自定义目录测试完成！")
        
    finally:
        # 清理测试环境
        print(f"\n清理测试环境: {test_root}")
        shutil.rmtree(test_root, ignore_errors=True)

if __name__ == '__main__':
    run_test_with_custom_dirs()