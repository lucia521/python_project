import json
import csv

class StudentAnalyzer:
    def __init__(self):
        self.students = []

    def save_student_data(self,students, filename="students.json"):
        """保存学生数据到JSON文件"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump(students, f, ensure_ascii=False, indent=2)
            print(f" 学生数据已保存到 {filename}")
            return True
        except Exception as e:
            print(f"保存失败: {e}")
            return False

    def add_student(self, student_id, name, scores):
        self.students.append({
            "id": student_id,
            "name": name,
            "scores": scores,
            "total": sum(scores.values()),
            "average": sum(scores.values()) / len(scores) if scores else 0
        })

    def get_top_students(self, n=3):
        return sorted(self.students, key=lambda x: x["average"], reverse=True)[:n]

    def get_statistics(self):
        if not self.students:
            return {}

        averages = [s["average"] for s in self.students]
        all_scores = [score for s in self.students for score in s["scores"].values()]

        return {
            "total": len(self.students),
            "avg_average": sum(averages) / len(averages),
            "max_average": max(averages),
            "min_average": min(averages),
            "pass_rate": len([s for s in self.students if s["average"] >= 60]) / len(self.students) * 100
        }

    def export_report(self, filename="analysis_report.json"):
        report = {
            "date": "2026-03-16",
            "statistics": self.get_statistics(),
            "top_students": [
                {"id": s["id"], "name": s["name"], "average": s["average"]}
                for s in self.get_top_students(3)
            ],
            "all_students": self.students
        }


        self.save_student_data(report, filename)
        return True


# 使用分析工具
analyzer = StudentAnalyzer()
analyzer.add_student(1001, "张三", {"math": 85, "english": 90, "programming": 88})
analyzer.add_student(1002, "李四", {"math": 92, "english": 88, "programming": 94})
analyzer.add_student(1003, "王五", {"math": 78, "english": 85, "programming": 82})
analyzer.add_student(1004, "赵六", {"math": 65, "english": 70, "programming": 68})
analyzer.add_student(1005, "钱七", {"math": 45, "english": 50, "programming": 55})

stats = analyzer.get_statistics()
print("📊 学生成绩统计:")
for key, value in stats.items():
    if isinstance(value, float):
        print(f"  {key}: {value:.2f}")
    else:
        print(f"  {key}: {value}")

print("\n🏆 前三名学生:")
for i, student in enumerate(analyzer.get_top_students(3), 1):
    print(f"  第{i}名: {student['name']} (平均分: {student['average']:.2f})")

analyzer.export_report()
