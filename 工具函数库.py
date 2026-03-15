"""
my_utils.py
个人工具函数库
创建日期：2026-03-14
"""

import csv
import json


def read_csv_to_list(filepath):
    """
    读取CSV文件，返回列表形式的行数据

    参数：
        filepath: CSV文件路径

    返回：
        list: 每行作为一个列表的二维列表
    """
    data = []
    try:
        with open(filepath, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            for row in csv_reader:
                data.append(row)
        return data
    except FileNotFoundError:
        print(f"错误：找不到文件 {filepath}")
        return []
    except Exception as e:
        print(f"读取CSV时出错: {e}")
        return []


def save_to_json(data, filepath):
    """
    将数据保存为JSON文件

    参数：
        data: 要保存的数据（字典或列表）
        filepath: 输出文件路径
    """
    try:
        with open(filepath, 'w', encoding='utf-8') as file:
            json.dump(data, file, ensure_ascii=False, indent=4)
        print(f"数据已保存到 {filepath}")
    except Exception as e:
        print(f"保存JSON时出错: {e}")


def filter_positive_numbers(num_list):
    """
    过滤出列表中的所有正数

    参数：
        num_list: 数字列表

    返回：
        list: 正数列表
    """
    # 使用列表推导式
    return [num for num in num_list if num > 0]
    # 或者使用filter：
    # return list(filter(lambda x: x > 0, num_list))


def get_even_squares(limit):
    """
    生成从0到limit（包含）的所有偶数的平方列表

    参数：
        limit: 上限值

    返回：
        list: 偶数平方列表
    """
    return [i ** 2 for i in range(limit + 1) if i % 2 == 0]


def count_word_frequencies(text):
    """
    统计字符串中单词频率（进阶工具函数）

    参数：
        text: 英文文本字符串

    返回：
        dict: 单词->出现次数的字典
    """
    # 简单分割，实际应用中可能需要更复杂的处理
    words = text.lower().split()
    freq_dict = {}
    for word in words:
        # 去除常见标点（简单处理）
        word = word.strip('.,!?;:"')
        if word:
            freq_dict[word] = freq_dict.get(word, 0) + 1
    return freq_dict


# 测试代码块
if __name__ == '__main__':
    print("=== 测试 my_utils.py 中的函数 ===")

    # 测试1：过滤正数
    test_nums = [1, -3, 5, 0, -8, 10]
    positives = filter_positive_numbers(test_nums)
    print(f"过滤正数 {test_nums} -> {positives}")

    # 测试2：获取偶数平方
    squares = get_even_squares(10)
    print(f"0-10的偶数平方: {squares}")

    # 测试3：单词频率统计
    test_text = "hello world hello python world test"
    freq = count_word_frequencies(test_text)
    print(f"单词频率: {freq}")

    # 测试4：保存JSON（模拟）
    sample_data = {"name": "测试", "scores": [85, 92, 78]}
    save_to_json(sample_data, "test_output.json")
    print("测试完成！请查看生成的 test_output.json 文件")
