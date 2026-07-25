#!/usr/bin/env python3
"""
简单的股票分析脚本
"""

import yfinance as yf
import pandas as pd
import json
from datetime import datetime
import os

def analyze_stock(ticker="AAPL", period="1mo"):
    """分析单只股票"""
    print(f"📈 分析 {ticker}...")
    
    try:
        # 下载数据
        stock = yf.Ticker(ticker)
        df = stock.history(period=period)
        
        if df.empty:
            return None
        
        # 计算基本指标
        current_price = df['Close'].iloc[-1]
        price_change = ((current_price / df['Close'].iloc[0]) - 1) * 100
        avg_volume = df['Volume'].mean()
        
        # 生成报告
        report = {
            "ticker": ticker,
            "analysis_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "current_price": float(current_price),
            "price_change_percent": float(price_change),
            "period": period,
            "data_points": len(df),
            "date_range": {
                "start": df.index[0].strftime("%Y-%m-%d"),
                "end": df.index[-1].strftime("%Y-%m-%d")
            },
            "statistics": {
                "high": float(df['High'].max()),
                "low": float(df['Low'].min()),
                "avg_volume": int(avg_volume),
                "volatility": float(df['Close'].pct_change().std() * 100)
            }
        }
        
        print(f"✅ {ticker}: ${current_price:.2f} ({price_change:+.2f}%)")
        return report
        
    except Exception as e:
        print(f"❌ {ticker} 分析失败: {e}")
        return None

def main():
    """主函数"""
    print("=" * 50)
    print("📊 简单股票分析")
    print("=" * 50)
    
    # 分析股票列表
    tickers = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA", "NVDA"]
    period = "1mo"
    
    all_reports = []
    
    for ticker in tickers:
        report = analyze_stock(ticker, period)
        if report:
            all_reports.append(report)
    
    # 保存报告
    if all_reports:
        output_dir = "reports"
        os.makedirs(output_dir, exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # JSON 报告
        json_file = f"{output_dir}/stock_report_{timestamp}.json"
        with open(json_file, 'w') as f:
            json.dump({
                "analysis_date": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "total_stocks": len(all_reports),
                "reports": all_reports
            }, f, indent=2)
        
        # CSV 报告
        csv_data = []
        for report in all_reports:
            csv_data.append({
                "Ticker": report["ticker"],
                "Price": report["current_price"],
                "Change%": report["price_change_percent"],
                "High": report["statistics"]["high"],
                "Low": report["statistics"]["low"],
                "Volume": report["statistics"]["avg_volume"]
            })
        
        csv_file = f"{output_dir}/stock_summary_{timestamp}.csv"
        pd.DataFrame(csv_data).to_csv(csv_file, index=False)
        
        print(f"\n📄 报告已保存:")
        print(f"   JSON: {json_file}")
        print(f"   CSV: {csv_file}")
        
        # 打印摘要
        print(f"\n📊 分析摘要:")
        print(f"   分析股票数: {len(all_reports)}/{len(tickers)}")
        
        avg_change = sum(r["price_change_percent"] for r in all_reports) / len(all_reports)
        print(f"   平均涨跌幅: {avg_change:+.2f}%")
        
        best = max(all_reports, key=lambda x: x["price_change_percent"])
        worst = min(all_reports, key=lambda x: x["price_change_percent"])
        print(f"   表现最佳: {best['ticker']} ({best['price_change_percent']:+.2f}%)")
        print(f"   表现最差: {worst['ticker']} ({worst['price_change_percent']:+.2f}%)")
    
    print(f"\n✅ 分析完成!")

if __name__ == "__main__":
    main()
