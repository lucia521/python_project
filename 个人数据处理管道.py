"""
main.py
个人数据处理管道
"""

from data_utils import FileHandler, DataCleaner
from typing import List, Dict
import json


def analyze_user_data(filepath: str) -> Dict:
    """
    分析用户数据，生成报告
    """
    # 1. 读取数据
    data = FileHandler.read_file(filepath)
    print(f"📊 原始数据行数: {len(data)}")

    # 2. 数据清洗（使用推导式和lambda）
    # 过滤无效数据
    valid_data = [
        user for user in data
        if user.get('age') and 18 <= user['age'] <= 100
           and user.get('score') and 0 <= user['score'] <= 100
    ]

    # 3. 数据分析
    if not valid_data:
        return {"error": "无有效数据"}

    # 使用map/filter计算统计信息
    scores = list(map(lambda x: x['score'], valid_data))
    ages = list(map(lambda x: x['age'], valid_data))

    # 推导式生成用户分组
    high_scorers = [
        user['name'] for user in valid_data
        if user['score'] >= 90
    ]

    age_groups = {
        'young': [user['name'] for user in valid_data if user['age'] < 30],
        'middle': [user['name'] for user in valid_data if 30 <= user['age'] < 50],
        'senior': [user['name'] for user in valid_data if user['age'] >= 50]
    }

    # 4. 生成报告
    report = {
        "total_users": len(valid_data),
        "avg_score": sum(scores) / len(scores),
        "avg_age": sum(ages) / len(ages),
        "high_scorers": high_scorers,
        "high_scorer_count": len(high_scorers),
        "age_groups": age_groups,
        "score_distribution": {
            "A(>=90)": len([s for s in scores if s >= 90]),
            "B(80-89)": len([s for s in scores if 80 <= s < 90]),
            "C(<80)": len([s for s in scores if s < 80])
        }
    }

    return report


def main():
    """主函数"""
    print("🚀 启动数据处理管道...")

    # 1. 生成测试数据
    test_data = [
        {"name": f"User{i}", "age": 20 + i % 40, "score": 60 + i * 2}
        for i in range(1, 21)
    ]

    # 添加一些无效数据
    test_data.extend([
        {"name": "Invalid1", "age": 150, "score": 100},
        {"name": "Invalid2", "age": 25, "score": -10},
        {"name": "", "age": 30, "score": 85}
    ])

    # 2. 保存测试数据
    FileHandler.save_file(test_data, "data/test_users.json")

    # 3. 分析数据
    report = analyze_user_data("data/test_users.json")

    # 4. 保存分析结果
    FileHandler.save_file(report, "output/analysis_report.json")

    # 5. 打印摘要
    print("\n📈 分析报告摘要:")
    print(f"有效用户数: {report.get('total_users', 0)}")
    print(f"平均分数: {report.get('avg_score', 0):.1f}")
    print(f"高分用户: {', '.join(report.get('high_scorers', []))}")

    # 6. 使用我们的算法工具
    from data_utils.text_processor import StringProcessor
    test_str = "programming"
    print(f"\n🔤 字符串分析:")
    print(f"'{test_str}' 第一个唯一字符索引: {StringProcessor.first_unique_char(test_str)}")
    print(f"'{test_str}' 最常见字符: {StringProcessor.most_common_char(test_str)}")


if __name__ == "__main__":
    main()
