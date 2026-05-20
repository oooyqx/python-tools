import os
from PIL import Image
import math
from datetime import datetime
import msvcrt  # Windows按键检测

def get_layout(num_images):
    """
    根据图片数量确定布局
    返回 (列数, 行数)
    """
    if num_images < 3:
        return (num_images, 1)
    elif num_images == 4:
        return (2, 2)
    elif num_images > 4 and num_images < 7:
        return (3, 2)
    elif num_images > 6 and num_images < 17:
        if num_images <= 8:
            return (4, 2)
        elif num_images <= 12:
            return (4, 3)
        else:
            return (4, 4)
    else:  # num_images >= 17
        cols = 8
        rows = math.ceil(num_images / cols)
        return (cols, rows)

def wait_key():
    """等待用户按任意键"""
    print("\n按任意键继续...")
    msvcrt.getch()

def merge_images(folder_path):
    """
    将文件夹中的图片按规则拼接，带黑色背景
    
    参数:
    folder_path: 输入图片文件夹路径
    """
    try:
        # 获取脚本所在目录
        script_dir = os.path.dirname(os.path.abspath(__file__))
        
        # 生成输出文件名（使用时间戳避免重名）
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_path = os.path.join(script_dir, f'merged_{timestamp}.png')
        
        # 支持的图片格式
        image_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')
        
        # 检查输入路径是否存在
        if not os.path.exists(folder_path):
            print(f"错误: 找不到文件夹 '{folder_path}'")
            wait_key()
            return None
        
        # 获取所有图片文件
        image_files = [f for f in os.listdir(folder_path) 
                      if os.path.splitext(f.lower())[1] in image_extensions]
        
        if not image_files:
            print(f"错误: 在文件夹 '{folder_path}' 中没有找到支持的图片文件")
            print(f"支持的格式: {', '.join(image_extensions)}")
            wait_key()
            return None
        
        print(f"找到 {len(image_files)} 个图片文件")
        print("-" * 50)
        
        # 获取布局
        cols, rows = get_layout(len(image_files))
        print(f"使用 {cols}x{rows} 的布局排列图片")
        
        # 读取所有图片并转换为RGBA模式
        images = []
        for idx, img_file in enumerate(image_files, 1):
            try:
                img_path = os.path.join(folder_path, img_file)
                img = Image.open(img_path)
                # 确保图片为RGBA模式
                if img.mode != 'RGBA':
                    img = img.convert('RGBA')
                images.append(img)
                print(f"进度: [{idx}/{len(image_files)}] 已加载: {img_file}")
            except Exception as e:
                print(f"警告: 无法处理图片 '{img_file}': {str(e)}")
                continue
        
        if not images:
            print("错误: 没有可用的图片可以处理")
            wait_key()
            return None
        
        print("-" * 50)
        print("正在处理图片...")
        
        # 获取所有图片中最大的宽度和高度
        max_width = max(img.width for img in images)
        max_height = max(img.height for img in images)
        
        # 创建黑色背景的画布
        result = Image.new('RGBA', (max_width * cols, max_height * rows), (0, 0, 0, 255))  # 修改这里，使用黑色背景
        
        # 遍历所有图片并粘贴到对应位置
        for idx, img in enumerate(images):
            if idx >= cols * rows:
                print(f"警告: 超出布局范围的 {len(images) - (cols * rows)} 张图片将被忽略")
                break
                
            # 调整图片大小至统一尺寸，保持透明通道
            if img.size != (max_width, max_height):
                img = img.resize((max_width, max_height), Image.Resampling.LANCZOS)
            
            # 计算位置
            x = (idx % cols) * max_width
            y = (idx // cols) * max_height
            
            # 创建一个黑色背景的新图片
            bg = Image.new('RGBA', img.size, (0, 0, 0, 255))
            # 将原图片合成到黑色背景上
            bg.paste(img, (0, 0), img)
            # 将合成后的图片粘贴到结果画布上
            result.paste(bg, (x, y))
        
        # 保存为PNG格式
        result.save(output_path, format='PNG', optimize=True)
        print("-" * 50)
        print(f"处理完成!")
        print(f"输出图片已保存至:\n{output_path}")
        print(f"图片大小: {result.size[0]}x{result.size[1]} 像素")
        
        # 打开输出文件所在的文件夹
        os.system(f'explorer /select,"{output_path}"')
        
        wait_key()
        return output_path
        
    except Exception as e:
        print(f"错误: {str(e)}")
        wait_key()
        return None

def main():
    # 设置控制台窗口标题
    os.system('title 图片拼接工具')
    
    # 清理控制台
    os.system('cls')
    
    # 打印欢迎信息
    print("=" * 50)
    print("              图片拼接工具")
    print("=" * 50)
    print("支持的图片格式: PNG, JPG, JPEG, BMP, GIF")
    print("输出文件将保存在脚本所在目录")
    print("-" * 50)
    
    while True:
        # 获取用户输入
        folder_path = input("\n请输入图片文件夹路径 (输入 'q' 退出): ").strip()
        
        # 检查是否退出
        if folder_path.lower() == 'q':
            print("\n感谢使用！")
            wait_key()
            break
        
        # 处理带引号的路径
        if (folder_path.startswith('"') and folder_path.endswith('"')) or \
           (folder_path.startswith("'") and folder_path.endswith("'")):
            folder_path = folder_path[1:-1]
        
        # 处理图片
        merge_images(folder_path)
        
        print("\n是否继续处理其他文件夹？")

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n程序发生错误: {str(e)}")
        wait_key()