"""
file_io.py
生产级文件读写工具
支持：CSV、JSON、Excel、TXT
"""

import pandas as pd
import json
import csv
import os
from typing import Union, List, Dict, Any
from pathlib import Path


class FileHandler:
    """统一文件处理器"""

    @staticmethod
    def read_file(filepath: str, file_type: str = None) -> Union[List, Dict, pd.DataFrame]:
        """
        智能读取文件，自动判断类型

        参数：
            filepath: 文件路径
            file_type: 可选，强制指定类型 (csv/json/excel/txt)

        返回：
            对应格式的数据
        """
        if not os.path.exists(filepath):
            raise FileNotFoundError(f"文件不存在: {filepath}")

        # 自动检测文件类型
        if file_type is None:
            ext = Path(filepath).suffix.lower()
            if ext == '.csv':
                file_type = 'csv'
            elif ext == '.json':
                file_type = 'json'
            elif ext in ['.xlsx', '.xls']:
                file_type = 'excel'
            else:
                file_type = 'txt'

        # 分类型读取
        try:
            if file_type == 'csv':
                return pd.read_csv(filepath)
            elif file_type == 'json':
                with open(filepath, 'r', encoding='utf-8') as f:
                    return json.load(f)
            elif file_type == 'excel':
                return pd.read_excel(filepath)
            elif file_type == 'txt':
                with open(filepath, 'r', encoding='utf-8') as f:
                    return [line.strip() for line in f if line.strip()]
            else:
                raise ValueError(f"不支持的文件类型: {file_type}")

        except Exception as e:
            print(f"读取文件失败: {e}")
            return None

    @staticmethod
    def save_file(data: Any, filepath: str, file_type: str = None, **kwargs):
        """
        智能保存文件

        参数：
            data: 要保存的数据
            filepath: 保存路径
            file_type: 文件类型
            **kwargs: 其他参数，如index=False for CSV
        """
        # 确保目录存在
        os.makedirs(os.path.dirname(filepath), exist_ok=True)

        if file_type is None:
            ext = Path(filepath).suffix.lower()
            file_type = ext[1:] if ext else 'json'

        try:
            if file_type in ['csv', 'excel'] and isinstance(data, pd.DataFrame):
                if file_type == 'csv':
                    data.to_csv(filepath, **kwargs)
                else:
                    data.to_excel(filepath, **kwargs)
            elif file_type == 'json':
                with open(filepath, 'w', encoding='utf-8') as f:
                    json.dump(data, f, ensure_ascii=False, indent=2)
            else:
                with open(filepath, 'w', encoding='utf-8') as f:
                    f.write(str(data))
            print(f"✓ 文件已保存: {filepath}")
        except Exception as e:
            print(f"保存文件失败: {e}")


# 快捷函数
def quick_read(filepath: str) -> Any:
    """快速读取文件"""
    return FileHandler.read_file(filepath)


def quick_save(data: Any, filepath: str) -> None:
    """快速保存文件"""
    FileHandler.save_file(data, filepath)
