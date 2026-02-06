import pandas as pd
import numpy as np
import os

class NBAPlayerAnalyzer:
    """
    基于NumPy的NBA球员数据分析器。
    负责加载数据、计算高级指标并导出Top 100榜单。
    """
    
    def __init__(self, file_path):
        """
        初始化：加载数据并将关键列转换为NumPy数组以提高计算效率。
        """
        print(f"正在加载数据: {file_path}...")
        # 加载数据
        self.df = pd.read_csv(file_path, sep='\t')
        
        # 将列转换为NumPy数组 (ndarrays)
        self.player_names = self.df['Player'].to_numpy()
        self.seasons = self.df['Season'].to_numpy()
        self.minutes = self.df['MIN'].to_numpy()
        self.games_played = self.df['GP'].to_numpy()
        
        # 投篮数据
        self.fgm = self.df['FGM'].to_numpy() # 命中
        self.fga = self.df['FGA'].to_numpy() # 出手
        self.tpm = self.df['3PM'].to_numpy() # 三分命中
        self.tpa = self.df['3PA'].to_numpy() # 三分出手
        self.ftm = self.df['FTM'].to_numpy() # 罚球命中
        self.fta = self.df['FTA'].to_numpy() # 罚球出手
        
        # 其他统计
        self.pts = self.df['PTS'].to_numpy()
        self.blk = self.df['BLK'].to_numpy()
        self.stl = self.df['STL'].to_numpy()
        
        # 用于存储计算结果的字典
        self.metrics = {}

    def safe_divide(self, numerator, denominator):
        """
        辅助函数：安全除法，处理除以零的情况（将结果设为0）。
        """
        with np.errstate(divide='ignore', invalid='ignore'):
            result = np.true_divide(numerator, denominator)
            result[~np.isfinite(result)] = 0  # 将 inf/nan 替换为 0
        return result

    def calculate_metrics(self):
        """
        利用NumPy的向量化操作计算所有要求的指标。
        """
        print("正在计算指标...")
        
        # 1. 各项命中率 Accuracy
        self.metrics['Field_Goal_Accuracy'] = self.safe_divide(self.fgm, self.fga)
        self.metrics['Three_Point_Accuracy'] = self.safe_divide(self.tpm, self.tpa)
        self.metrics['Free_Throw_Accuracy'] = self.safe_divide(self.ftm, self.fta)
        
        # 2. 每分钟得分 Points per Minute
        self.metrics['Points_Per_Minute'] = self.safe_divide(self.pts, self.minutes)
        
        # 3. 整体投篮命中率 Overall Shooting Accuracy
        # 定义: (总命中数) / (总出手数)
        total_makes = self.fgm + self.ftm
        total_attempts = self.fga + self.fta
        self.metrics['Overall_Shooting_Accuracy'] = self.safe_divide(total_makes, total_attempts)
        
        # 4. 场均盖帽和抢断 Blocks/Steals per Game
        self.metrics['Blocks_Per_Game'] = self.safe_divide(self.blk, self.games_played)
        self.metrics['Steals_Per_Game'] = self.safe_divide(self.stl, self.games_played)
        
        # 额外：场均得分（用于生成更有意义的榜单）
        self.metrics['Points_Per_Game'] = self.safe_divide(self.pts, self.games_played)

    def export_top_100(self, metric_name, output_filename):
        """
        获取指定指标的前100名球员，并导出为CSV。
        """
        if metric_name not in self.metrics:
            print(f"错误: 指标 {metric_name} 未计算。")
            return

        values = self.metrics[metric_name]
        
        # 使用 argsort 获取排序后的索引 (从大到小)
        sorted_indices = np.argsort(values)[::-1]
        top_100_indices = sorted_indices[:100]
        
        # 构建结果 DataFrame
        top_df = pd.DataFrame({
            'Rank': range(1, 101),
            'Player': self.player_names[top_100_indices],
            'Season': self.seasons[top_100_indices],
            metric_name: values[top_100_indices]
        })
        
        top_df.to_csv(output_filename, index=False)
        print(f"已导出: {output_filename}")

    def run_analysis(self):
        """执行完整分析流程"""
        self.calculate_metrics()
        
        # 导出所有要求的 Top 100 列表
        self.export_top_100('Field_Goal_Accuracy', 'Top100_Field_Goal_Accuracy.csv')
        self.export_top_100('Three_Point_Accuracy', 'Top100_Three_Point_Accuracy.csv')
        self.export_top_100('Free_Throw_Accuracy', 'Top100_Free_Throw_Accuracy.csv')
        self.export_top_100('Points_Per_Minute', 'Top100_Points_Per_Minute.csv')
        self.export_top_100('Overall_Shooting_Accuracy', 'Top100_Overall_Shooting_Accuracy.csv')
        self.export_top_100('Blocks_Per_Game', 'Top100_Blocks_Per_Game.csv')
        self.export_top_100('Steals_Per_Game', 'Top100_Steals_Per_Game.csv')
        # 额外导出场均得分
        self.export_top_100('Points_Per_Game', 'Top100_Points_Per_Game.csv')

if __name__ == "__main__":
    # 确保文件名正确
    analyzer = NBAPlayerAnalyzer('NBA_Player_Stats.tsv')
    analyzer.run_analysis()
    print("所有分析完成！")