import os
from PIL import Image
from pathlib import Path

def make_square(image):
    """
    将图片转换为正方形，通过在较短边两侧添加透明像素
    """
    width, height = image.size
    
    # 如果已经是正方形，直接返回
    if width == height:
        return image
    
    # 确定目标尺寸
    new_size = max(width, height)
    
    # 创建新的透明背景图片
    result = Image.new('RGBA', (new_size, new_size), (0, 0, 0, 0))
    
    # 计算粘贴位置
    if width < height:
        # 图片是竖向的，需要在左右添加透明像素
        paste_x = (new_size - width) // 2
        paste_y = 0
    else:
        # 图片是横向的，需要在上下添加透明像素
        paste_x = 0
        paste_y = (new_size - height) // 2
    
    # 如果原图没有透明通道，转换为RGBA模式
    if image.mode != 'RGBA':
        image = image.convert('RGBA')
    
    # 将原图粘贴到新图上
    result.paste(image, (paste_x, paste_y))
    return result

def process_directory(input_dir):
    """
    处理指定目录及其子目录下的所有图片
    """
    # 支持的图片格式
    image_extensions = {'.png', '.jpg', '.jpeg', '.bmp', '.webp'}
    
    # 遍历目录
    for root, dirs, files in os.walk(input_dir):
        for filename in files:
            # 检查文件扩展名
            if Path(filename).suffix.lower() in image_extensions:
                input_path = os.path.join(root, filename)
                try:
                    # 打开图片
                    with Image.open(input_path) as img:
                        # 转换为正方形
                        square_img = make_square(img)
                        
                        # 构建输出路径（保持原始文件名）
                        output_path = input_path
                        
                        # 如果原格式不支持透明度，转换为PNG
                        if img.format not in ['PNG', 'WEBP']:
                            output_path = str(Path(input_path).with_suffix('.png'))
                        
                        # 保存处理后的图片
                        square_img.save(output_path)
                        print(f"处理成功: {input_path}")
                        
                except Exception as e:
                    print(f"处理失败 {input_path}: {str(e)}")

def main():
    # 获取用户输入的目录路径
    input_dir = input("请输入要处理的图片目录路径: ")
    
    # 检查目录是否存在
    if not os.path.isdir(input_dir):
        print("错误：指定的目录不存在！")
        return
    
    # 处理目录
    print(f"开始处理目录: {input_dir}")
    process_directory(input_dir)
    print("处理完成！")

if __name__ == "__main__":
    main()