"""
ICO to PNG 批量转换工具
功能：将当前目录下所有.ico文件转换为.png格式，保持原始尺寸
"""

from pathlib import Path

from PIL import Image


def convert_ico_to_png(ico_path, output_dir=None):
    """
    将单个ICO文件转换为PNG

    参数:
        ico_path: ICO文件路径
        output_dir: 输出目录，默认为None（与原文件同目录）
    """
    try:
        # 打开ICO文件
        img = Image.open(ico_path)

        # 获取ICO中最大尺寸的图像
        # ICO文件可能包含多个尺寸，这里选择第一个（通常是最大的）
        img = img.convert('RGBA')

        # 构建输出文件路径
        ico_file = Path(ico_path)
        if output_dir:
            output_path = Path(output_dir) / f"{ico_file.stem}.png"
        else:
            output_path = ico_file.with_suffix('.png')

        # 保存为PNG格式
        img.save(output_path, 'PNG')

        print(f"✓ 成功转换: {ico_file.name} -> {output_path.name} (尺寸: {img.size[0]}x{img.size[1]})")
        return True

    except Exception as e:
        print(f"✗ 转换失败: {ico_path} - 错误: {str(e)}")
        return False


def batch_convert_ico_to_png(directory=None):
    """
    批量转换目录中的所有ICO文件

    参数:
        directory: 目标目录，默认为None（当前脚本所在目录）
    """
    # 获取目标目录
    if directory is None:
        directory = Path(__file__).parent
    else:
        directory = Path(directory)

    # 确保目录存在
    if not directory.exists():
        print(f"错误: 目录不存在 - {directory}")
        return

    # 查找所有.ico文件
    ico_files = list(directory.glob('*.ico'))

    if not ico_files:
        print(f"在目录 {directory} 中未找到.ico文件")
        return

    print(f"找到 {len(ico_files)} 个ICO文件")
    print("-" * 60)

    # 转换统计
    success_count = 0
    fail_count = 0

    # 逐个转换
    for ico_file in ico_files:
        if convert_ico_to_png(ico_file):
            success_count += 1
        else:
            fail_count += 1

    # 输出统计信息
    print("-" * 60)
    print(f"转换完成！成功: {success_count}, 失败: {fail_count}")


def main():
    """主函数"""
    print("=" * 60)
    print("ICO to PNG 批量转换工具")
    print("=" * 60)

    # 执行批量转换（转换脚本所在目录的所有.ico文件）
    batch_convert_ico_to_png()

    print("\n按回车键退出...")
    input()


if __name__ == "__main__":
    main()