# 视频图片分类工具

一个简单的工具，用于将视频和图片文件分类到不同的文件夹中并保持文件树不变。 简而言之，我是用来分开浮力机们视频跟图片混杂的文件夹的。

## 功能特点

- 自动分类视频和图片文件
- 提供图形界面，操作简单直观
- 支持批量处理多个文件
- 可选择是否在处理后删除原文件

## 安装方法

### 方法一：直接运行可执行文件

1. 从 [Releases](https://github.com/jinsu2000/Categorize-files-and-images/releases) 页面下载最新的可执行文件
2. 双击运行 `视频图片分类工具.exe` 即可

### 方法二：从源代码运行

1. 克隆本仓库
   ```bash
   git clone https://github.com/jinsu2000/Categorize-files-and-images.git
   cd Categorize-files-and-images
   ```

2. 安装依赖
   ```bash
   pip install -r requirements.txt
   ```

3. 运行程序
   ```bash
   python run_gui.py
   ```

## 使用方法

1. 打开程序，点击 "选择文件" 按钮选择要分类的视频或图片文件
2. 选择目标文件夹，分类后的文件将保存在此目录
3. 选择分类方式（按年/月/日）
4. 如需在分类后删除原文件，勾选 "拆分后删除原文件" 选项
5. 点击 "开始处理" 按钮开始分类
6. 处理完成后，会显示处理结果

## 支持的文件格式

- 视频文件：.mp4, .avi, .mov, .wmv, .flv, .mkv, .webm, .mts, .m2t, .ts, .m4v, .aac
- 图片文件：.jpg, .jpeg, .png, .bmp, .gif

## 技术实现

- 使用 Python 编写
- 使用 Tkinter 构建图形界面
- 使用 OpenCV 读取视频文件的元数据
- 使用 PIL 读取图片文件的元数据

## 项目结构

```
vid-pic/
├── gui.py          # 图形界面代码
├── main.py         # 核心功能代码
├── run_gui.py      # 程序入口
├── test.py         # 测试代码
├── test_custom_dirs.py  # 自定义目录测试
├── .gitignore      # Git 忽略文件
└── README.md       # 项目说明
```

## 许可证

本项目采用 MIT 许可证。详见 LICENSE 文件。

## 贡献

欢迎提交 Issue 和 Pull Request 来改进这个项目！

## 联系方式

如有问题或建议，请通过以下方式联系：

- GitHub: [jinsu2000](https://github.com/jinsu2000)
- Email: jinsu2000@example.com