#!/usr/bin/env python3
"""
文字识别(OCR)工具
痛点：图片里的文字无法复制，需要手动输入
"""
import os
import sys

def image_to_text(input_image, lang='chi_sim+eng'):
    """图片转文字"""
    print(f"🔍 识别文字: {input_image}")
    print(f"  语言: {lang}")
    
    try:
        import pytesseract
        from PIL import Image
        
        img = Image.open(input_image)
        text = pytesseract.image_to_string(img, lang=lang)
        
        print("\n" + "="*50)
        print("识别结果:")
        print("="*50)
        print(text)
        print("="*50)
        
        # 保存结果
        output_file = input_image.rsplit('.', 1)[0] + '.txt'
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(text)
        print(f"\n✅ 已保存到: {output_file}")
        return text
        
    except ImportError:
        print("⚠️ 需要安装: pip install pytesseract pillow")
        print("  同时需要安装Tesseract OCR引擎")
        return None
    except Exception as e:
        print(f"❌ 识别失败: {e}")
        return False

def batch_ocr(folder, output_file='results.txt'):
    """批量OCR"""
    print(f"📂 批量识别文件夹: {folder}")
    
    if not os.path.isdir(folder):
        print(f"❌ 不是有效目录: {folder}")
        return
    
    image_exts = ('.jpg', '.jpeg', '.png', '.bmp')
    images = [f for f in os.listdir(folder) if f.lower().endswith(image_exts)]
    
    if not images:
        print("📁 目录中没有图片")
        return
    
    results = []
    for i, img in enumerate(images, 1):
        print(f"\n[{i}/{len(images)}] 处理: {img}")
        img_path = os.path.join(folder, img)
        
        try:
            import pytesseract
            from PIL import Image
            img_obj = Image.open(img_path)
            text = pytesseract.image_to_string(img_obj, lang='chi_sim+eng')
            results.append(f"\n--- {img} ---\n{text}")
        except Exception as e:
            results.append(f"\n--- {img} ---\n错误: {e}")
    
    # 保存
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write('\n'.join(results))
    
    print(f"\n✅ 批量识别完成，结果保存到: {output_file}")
    return True

def main():
    print("="*50)
    print("📝 文字识别(OCR) v1.0")
    print("="*50)
    print("功能:")
    print("  1. 图片转文字")
    print("  2. 批量识别\n")
    
    if len(sys.argv) > 1:
        cmd = sys.argv[1]
        
        if cmd == 'batch':
            folder = sys.argv[2] if len(sys.argv) > 2 else './images'
            output = sys.argv[3] if len(sys.argv) > 3 else 'results.txt'
            batch_ocr(folder, output)
        else:
            input_file = cmd
            lang = sys.argv[2] if len(sys.argv) > 2 else 'chi_sim+eng'
            image_to_text(input_file, lang)
    else:
        print("用法:")
        print("  python ocr_tool.py <图片文件>")
        print("  python ocr_tool.py <图片> <语言>")
        print("  python ocr_tool.py batch <文件夹>")
        print("\n语言代码:")
        print("  chi_sim - 简体中文")
        print("  eng - 英文")
        print("  chi_sim+eng - 中英混合")

if __name__ == "__main__":
    main()
