import os
import sys
import tkinter as tk
from tkinter import filedialog, messagebox
import main

class VideoImageClassifier:
    def __init__(self, root):
        self.root = root
        self.root.title("视频图片分类工具")
        self.root.geometry("600x380")
        self.root.resizable(False, False)
        
        # 设置字体
        self.font = ("微软雅黑", 10)
        
        # 创建主框架
        self.main_frame = tk.Frame(root, padx=20, pady=20)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # 源文件夹选择
        self.source_label = tk.Label(self.main_frame, text="源文件夹:", font=self.font)
        self.source_label.grid(row=0, column=0, sticky=tk.W, pady=10)
        
        self.source_var = tk.StringVar()
        self.source_entry = tk.Entry(self.main_frame, textvariable=self.source_var, width=50, font=self.font)
        self.source_entry.grid(row=0, column=1, padx=10, pady=10)
        
        self.source_button = tk.Button(self.main_frame, text="浏览", command=self.select_source, font=self.font)
        self.source_button.grid(row=0, column=2, pady=10)
        
        # 输出目录选择
        self.output_label = tk.Label(self.main_frame, text="输出目录:", font=self.font)
        self.output_label.grid(row=1, column=0, sticky=tk.W, pady=10)
        
        self.output_var = tk.StringVar(value=".")
        self.output_entry = tk.Entry(self.main_frame, textvariable=self.output_var, width=50, font=self.font)
        self.output_entry.grid(row=1, column=1, padx=10, pady=10)
        
        self.output_button = tk.Button(self.main_frame, text="浏览", command=self.select_output, font=self.font)
        self.output_button.grid(row=1, column=2, pady=10)
        
        # 显示自动创建的子目录信息
        self.subdir_info = tk.Label(self.main_frame, text="程序将在此目录下自动创建 'video_copy' 和 'image_copy' 子目录", font=self.font, fg="#666666")
        self.subdir_info.grid(row=2, column=0, columnspan=3, pady=5)
        
        # 删除原文件选项
        self.delete_original_var = tk.BooleanVar(value=False)
        self.delete_original_check = tk.Checkbutton(self.main_frame, text="拆分后删除原文件", variable=self.delete_original_var, font=self.font)
        self.delete_original_check.grid(row=3, column=0, columnspan=3, pady=5)
        
        # 删除空文件夹选项
        self.delete_empty_var = tk.BooleanVar(value=False)
        self.delete_empty_check = tk.Checkbutton(self.main_frame, text="删除输出目录中的空文件夹", variable=self.delete_empty_var, font=self.font)
        self.delete_empty_check.grid(row=4, column=0, columnspan=3, pady=5)
        
        # 执行按钮
        self.execute_button = tk.Button(self.main_frame, text="开始分类", command=self.execute, font=('微软雅黑', 12, 'bold'), bg="#4CAF50", fg="white", height=2, width=20)
        self.execute_button.grid(row=5, column=0, columnspan=3, pady=20)
        
        # 状态标签
        self.status_var = tk.StringVar(value="就绪")
        self.status_label = tk.Label(self.main_frame, textvariable=self.status_var, font=self.font, fg="#666666")
        self.status_label.grid(row=6, column=0, columnspan=3)
    
    def select_source(self):
        """选择源文件夹"""
        folder = filedialog.askdirectory(title="选择源文件夹")
        if folder:
            self.source_var.set(folder)
    
    def select_output(self):
        """选择输出目录"""
        folder = filedialog.askdirectory(title="选择输出目录", mustexist=False)
        if folder:
            self.output_var.set(folder)
    
    def execute(self):
        """执行分类操作"""
        source_dir = self.source_var.get().strip()
        output_dir = self.output_var.get().strip()
        
        # 验证输入
        if not source_dir:
            messagebox.showerror("错误", "请选择源文件夹！")
            return
        
        if not os.path.exists(source_dir):
            messagebox.showerror("错误", f"源文件夹 '{source_dir}' 不存在！")
            return
        
        if not output_dir:
            messagebox.showerror("错误", "请选择输出目录！")
            return
        
        # 构建视频和图片目录路径
        video_dir = os.path.join(output_dir, "video_copy")
        image_dir = os.path.join(output_dir, "image_copy")
        
        # 确保目标目录不存在，避免覆盖
        if os.path.exists(video_dir):
            messagebox.showerror("错误", f"视频目录 '{video_dir}' 已存在！")
            return
        if os.path.exists(image_dir):
            messagebox.showerror("错误", f"图片目录 '{image_dir}' 已存在！")
            return
        
        # 更新状态
        self.status_var.set("正在处理...")
        self.root.update()
        
        try:
            # 调用main模块的功能
            # 由于main.py使用argparse，我们需要模拟命令行参数
            args = [sys.argv[0], source_dir, f"--video_dir={video_dir}", f"--image_dir={image_dir}"]
            if self.delete_original_var.get():
                args.append("--delete")
            if self.delete_empty_var.get():
                args.append("--delete-empty")
            sys.argv = args
            main.main()
            
            # 显示成功消息
            message = f"视频和图片分类完成！\n视频文件已保存到：{video_dir}\n图片文件已保存到：{image_dir}"
            if self.delete_original_var.get():
                message += "\n原文件已删除"
            if self.delete_empty_var.get():
                message += "\n空文件夹已删除"
            messagebox.showinfo("成功", message)
            self.status_var.set("完成")
        except Exception as e:
            messagebox.showerror("错误", f"处理过程中出错：{str(e)}")
            self.status_var.set("出错")

def run_gui():
    """运行GUI界面"""
    root = tk.Tk()
    app = VideoImageClassifier(root)
    root.mainloop()

if __name__ == "__main__":
    run_gui()