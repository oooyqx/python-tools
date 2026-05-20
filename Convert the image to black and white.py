import os
import sys
import traceback
from PIL import Image, ImageOps

def convert_to_professional_bw(input_path, output_path=None):
    """
    将图片转换为高质量黑白并保存，保留透明度
    使用更专业的转换方法，类似PS中的黑白调整
    """
    try:
        # 打开图片
        img = Image.open(input_path)
        
        # 保存原始模式和透明通道信息
        original_mode = img.mode
        has_alpha = 'A' in original_mode
        
        if has_alpha:
            # 如果有透明通道，先分离出来
            channels = img.split()
            if len(channels) == 4:  # RGBA
                r, g, b, alpha = channels
                
                # 创建RGB图像用于转换
                rgb_img = Image.merge("RGB", (r, g, b))
                
                # 使用ImageOps.grayscale获取更好的黑白效果
                gray_img = ImageOps.grayscale(rgb_img)
                
                # 创建新的灰度图像并保留透明通道
                bw_img = Image.new("RGBA", img.size)
                gray_channels = Image.merge("RGB", (gray_img, gray_img, gray_img))
                bw_channels = list(gray_channels.split())
                bw_channels.append(alpha)
                bw_img = Image.merge("RGBA", tuple(bw_channels))
            else:
                # 不标准的图像格式，使用安全的转换
                bw_img = img.convert('LA').convert(original_mode)
        else:
            # 没有透明通道的图像，直接使用ImageOps.grayscale
            bw_img = ImageOps.grayscale(img)
            
            # 如果原图是RGB或RGBA，转换回相同的模式
            if original_mode in ('RGB', 'RGBA'):
                if original_mode == 'RGB':
                    bw_img = Image.merge('RGB', (bw_img, bw_img, bw_img))
                else:  # RGBA
                    # 获取原始的alpha通道
                    _, _, _, alpha = img.split()
                    temp = Image.merge('RGB', (bw_img, bw_img, bw_img))
                    bw_img = Image.new('RGBA', img.size)
                    bw_img.paste(temp, (0, 0))
                    bw_img.putalpha(alpha)
        
        # 如果没有指定输出路径，则覆盖原图片
        if output_path is None:
            output_path = input_path
            
        # 保存黑白图片，保留原格式
        bw_img.save(output_path)
        print(f"已转换: {input_path}")
        return True
        
    except Exception as e:
        print(f"转换 {input_path} 时出错: {str(e)}")
        return False

def process_directory(directory):
    """
    递归处理目录下的所有图片文件
    """
    # 支持的图片扩展名
    image_extensions = ('.jpg', '.jpeg', '.png', '.bmp', '.gif', '.tiff', '.webp')
    
    # 计数器
    successful = 0
    failed = 0
    
    # 遍历目录中的所有文件和子目录
    for root, dirs, files in os.walk(directory):
        for file in files:
            # 检查文件是否是图片
            if file.lower().endswith(image_extensions):
                file_path = os.path.join(root, file)
                if convert_to_professional_bw(file_path):
                    successful += 1
                else:
                    failed += 1
    
    return successful, failed

def main():
    try:
        print("====== 专业图片黑白转换工具 ======")
        print("此工具将把指定目录下的所有图片转换为高质量黑白图片")
        print("效果类似于Photoshop中的"图像/调整/黑白"功能")
        print("支持的格式：JPG, JPEG, PNG, BMP, GIF, TIFF, WEBP\n")
        print("注意：此工具会正确处理透明度通道\n")
        
        # 检查是否已安装PIL/Pillow库
        try:
            from PIL import Image
            print("已检测到PIL库，程序可以正常运行。\n")
        except ImportError:
            print("错误：未安装PIL/Pillow库！")
            print("请运行以下命令安装：pip install Pillow")
            input("按Enter键退出...")
            return
        
        # 提示用户输入目录路径
        while True:
            directory = input("请输入图片所在目录路径（输入q退出）: ").strip()
            
            if directory.lower() == 'q':
                print("程序已退出")
                break
                
            # 检查目录是否存在
            if not os.path.isdir(directory):
                print(f"错误: 目录 '{directory}' 不存在，请重新输入\n")
                continue
            
            print(f"\n开始处理目录: {directory}")
            successful, failed = process_directory(directory)
            print(f"\n处理完成! 成功转换: {successful} 张图片, 失败: {failed} 张图片")
            
            choice = input("\n是否继续处理其他目录? (y/n): ").strip().lower()
            if choice != 'y':
                print("程序已退出")
                break
    
    except Exception as e:
        # 捕获所有未处理的异常
        print(f"\n程序运行中发生错误: {str(e)}")
        print("\n详细错误信息:")
        traceback.print_exc()
    
    finally:
        # 无论如何都会执行，确保窗口不会立即关闭
        print("\n处理完毕或遇到错误，程序即将退出...")
        input("按Enter键退出...")

if __name__ == "__main__":
    main()