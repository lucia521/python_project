"""
data_clean.py
智能数据清洗工具
"""

import pandas as pd
import numpy as np
from typing import List, Dict, Any, Optional


class DataCleaner:
    """数据清洗工具箱"""

    @staticmethod
    def clean_column_names(df: pd.DataFrame) -> pd.DataFrame:
        """清洗列名：小写、去空格、替换特殊字符"""
        df.columns = (
            df.columns
            .str.lower()
            .str.strip()
            .str.replace(r'[^\w]', '_', regex=True)
        )
        return df

    @staticmethod
    def handle_missing(df: pd.DataFrame, strategy: str = 'mean', columns: List[str] = None) -> pd.DataFrame:
        """
        处理缺失值

        策略：
            'mean' - 数值列用均值填充
            'median' - 中位数填充
            'mode' - 众数填充
            'drop' - 删除缺失行
            'zero' - 用0填充
        """
        df_clean = df.copy()

        if columns is None:
            columns = df.columns

        for col in columns:
            if col in df_clean.columns and df_clean[col].dtype in ['int64', 'float64']:
                if strategy == 'mean':
                    fill_value = df_clean[col].mean()
                elif strategy == 'median':
                    fill_value = df_clean[col].median()
                elif strategy == 'mode':
                    fill_value = df_clean[col].mode()[0] if not df_clean[col].mode().empty else 0
                elif strategy == 'zero':
                    fill_value = 0
                else:
                    continue

                df_clean[col] = df_clean[col].fillna(fill_value)

        if strategy == 'drop':
            df_clean = df_clean.dropna(subset=columns)

        return df_clean

    @staticmethod
    def remove_outliers_iqr(df: pd.DataFrame, column: str, multiplier: float = 1.5) -> pd.DataFrame:
        """用IQR方法去除异常值"""
        Q1 = df[column].quantile(0.25)
        Q3 = df[column].quantile(0.75)
        IQR = Q3 - Q1

        lower_bound = Q1 - multiplier * IQR
        upper_bound = Q3 + multiplier * IQR

        return df[(df[column] >= lower_bound) & (df[column] <= upper_bound)]

    @staticmethod
    def normalize_data(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
        """数据归一化 (0-1)"""
        df_norm = df.copy()
        for col in columns:
            if col in df_norm.columns and df_norm[col].dtype in ['int64', 'float64']:
                min_val = df_norm[col].min()
                max_val = df_norm[col].max()
                if max_val > min_val:  # 避免除零
                    df_norm[col] = (df_norm[col] - min_val) / (max_val - min_val)
        return df_norm
