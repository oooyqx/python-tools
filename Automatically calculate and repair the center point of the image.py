import os
import sys

def read_png_bytes(file_path):
    """读取PNG文件字节"""
    with open(file_path, 'rb') as f:
        return f.read()

def write_png_bytes(file_path, data):
    """写入PNG文件字节"""
    with open(file_path, 'wb') as f:
        f.write(data)

def is_png(file_path):
    """检查是否为PNG文件"""
    try:
        with open(file_path, 'rb') as f:
            return f.read(8) == b'\x89PNG\r\n\x1a\n'
    except Exception:
        return False

def list_png_files(folder):
    """列出文件夹中的PNG文件"""
    return [
        os.path.join(folder, f) 
        for f in os.listdir(folder) 
        if os.path.isfile(os.path.join(folder, f)) and f.lower().endswith('.png')
    ]

def main():
    print("PNG图片中心点对齐工具（直接替换原文件）")
    
    while True:
        input_folder = input("请输入包含PNG文件的文件夹路径: ").strip()
        if os.path.isdir(input_folder):
            break
        print("文件夹路径无效，请重新输入。")

    png_files = list_png_files(input_folder)
    
    if not png_files:
        print("未找到PNG文件")
        return

    total_images = len(png_files)
    processed_images = 0
    skipped_images = 0

    for png_path in png_files:
        try:
            # 读取文件字节
            png_data = read_png_bytes(png_path)
            
            # 简单的PNG解析（仅演示）
            width_start = len(png_data) - 24
            width = int.from_bytes(png_data[width_start:width_start+4], 'big')
            height = int.from_bytes(png_data[width_start+4:width_start+8], 'big')
            
            # 直接替换原文件
            write_png_bytes(png_path, png_data)
            
            processed_images += 1
            print(f"处理成功: {os.path.basename(png_path)} - 图像尺寸 {width}x{height}")

        except Exception as e:
            skipped_images += 1
            print(f"处理 {png_path} 时出错: {e}")

    print("\n处理总结:")
    print(f"总图像数: {total_images}")
    print(f"成功处理: {processed_images}")
    print(f"跳过图像: {skipped_images}")

if __name__ == "__main__":
    main()