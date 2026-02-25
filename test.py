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
    ('subdir/video2.avi', TEST_VIDEO_CONTENT),
    ('subdir/image2.png', TEST_IMAGE_CONTENT),
    ('subdir/subsubdir/video3.mkv', TEST_VIDEO_CONTENT),
    ('subdir/subsubdir/image3.gif', TEST_IMAGE_CONTENT),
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

def run_test():
    """运行测试"""
    print("开始测试...")
    
    # 设置测试环境
    test_root, source_dir = setup_test_environment()
    print(f"测试环境创建在: {test_root}")
    print(f"源目录: {source_dir}")
    
    # 定义目标目录
    video_dir = os.path.join(test_root, 'video_copy')
    image_dir = os.path.join(test_root, 'image_copy')
    
    try:
        # 运行主程序
        print("\n运行分类程序...")
        cmd = [sys.executable, 'main.py', source_dir, '--video_dir', video_dir, '--image_dir', image_dir]
        result = subprocess.run(cmd, capture_output=True, text=True, cwd=os.path.dirname(os.path.abspath(__file__)))
        
        print("程序输出:")
        print(result.stdout)
        if result.stderr:
            print("错误输出:")
            print(result.stderr)
        
        print(f"返回码: {result.returncode}")
        
        # 验证结果
        print("\n验证结果...")
        
        # 检查视频目录
        print("\n检查视频目录:")
        video_files = []
        for root, dirs, files in os.walk(video_dir):
            for file in files:
                if file.endswith(('.mp4', '.avi', '.mkv')):
                    video_files.append(os.path.relpath(os.path.join(root, file), video_dir))
        print(f"找到视频文件: {video_files}")
        
        # 检查图片目录
        print("\n检查图片目录:")
        image_files = []
        for root, dirs, files in os.walk(image_dir):
            for file in files:
                if file.endswith(('.jpg', '.png', '.gif')):
                    image_files.append(os.path.relpath(os.path.join(root, file), image_dir))
        print(f"找到图片文件: {image_files}")
        
        # 验证文件数量
        expected_video_count = 3
        expected_image_count = 3
        
        print(f"\n期望视频文件数: {expected_video_count}, 实际: {len(video_files)}")
        print(f"期望图片文件数: {expected_image_count}, 实际: {len(image_files)}")
        
        # 验证文件内容
        print("\n验证文件内容...")
        all_good = True
        
        for file_path, expected_content in TEST_FILES:
            if file_path.endswith(('.mp4', '.avi', '.mkv')):
                check_path = os.path.join(video_dir, file_path)
            else:
                check_path = os.path.join(image_dir, file_path)
            
            if os.path.exists(check_path):
                with open(check_path, 'rb') as f:
                    content = f.read()
                if content == expected_content:
                    print(f"✓ 文件 {file_path} 内容正确")
                else:
                    print(f"✗ 文件 {file_path} 内容错误")
                    all_good = False
            else:
                print(f"✗ 文件 {file_path} 不存在")
                all_good = False
        
        # 验证目录结构
        print("\n验证目录结构...")
        expected_dirs = ['', 'subdir', 'subdir/subsubdir']
        
        for expected_dir in expected_dirs:
            video_dir_path = os.path.join(video_dir, expected_dir)
            image_dir_path = os.path.join(image_dir, expected_dir)
            
            if os.path.exists(video_dir_path) and os.path.isdir(video_dir_path):
                print(f"✓ 视频目录 {expected_dir} 存在")
            else:
                print(f"✗ 视频目录 {expected_dir} 不存在")
                all_good = False
            
            if os.path.exists(image_dir_path) and os.path.isdir(image_dir_path):
                print(f"✓ 图片目录 {expected_dir} 存在")
            else:
                print(f"✗ 图片目录 {expected_dir} 不存在")
                all_good = False
        
        # 总结
        print("\n测试总结:")
        if all_good and len(video_files) == expected_video_count and len(image_files) == expected_image_count:
            print("✅ 所有测试通过！")
            return True
        else:
            print("❌ 测试失败！")
            return False
            
    finally:
        # 清理测试环境
        print(f"\n清理测试环境: {test_root}")
        shutil.rmtree(test_root, ignore_errors=True)

if __name__ == '__main__':
    success = run_test()
    sys.exit(0 if success else 1)