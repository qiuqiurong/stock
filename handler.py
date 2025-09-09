from server import mcp

import os
import json
import logging

from dotenv import load_dotenv

from modules.data_fetcher import StockDataFetcher
from modules.technical_analyzer import TechnicalAnalyzer
from modules.visualizer import Visualizer
from modules.ai_analyzer import AIAnalyzer

# 設定日誌
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# 載入環境變數
load_dotenv()


@mcp.tool(
    name="ashare_analysis",
    description="A股股票分析",
    tags="工具",
)
def ashare_analysis(symbol: str) -> str:
    """
    分析股票
    Args:
        symbol: A股股票或指數代碼 (如: 000001, 600001, 300001)
    """
    try:
        return pattern_run(symbol)
    except Exception as e:
        logger.error(f"Error analyzing stock pattern: {e}")
        return f"Failed to analyze stock pattern: {str(e)}"


@mcp.tool(
    name="get_ashare_quote",
    description="獲取A股行情資料",
    tags="工具",
)
def get_ashare_quote(symbol: str, period: str = "1周") -> str:
    """
    獲取股票行情資料
    Args:
        symbol: A股股票或指數代碼
        period: 週期 (1年, 6個月, 3個月, 1個月, 1周)
    """
    try:
        data_fetcher = StockDataFetcher()
        stock_data = data_fetcher.fetch_stock_data(symbol, period)
        return str(stock_data.to_dict())
    except Exception as e:
        logger.error(f"Error fetching quote: {e}")
        return f"Failed to fetch quote: {str(e)}"


@mcp.tool(
    name="get_ashare_news",
    description="獲取A股新聞",
    tags="工具",
)
def get_ashare_news(symbol: str) -> str:
    """
    獲取股票新聞
    Args:
        symbol: A股股票或指數代碼
    """
    try:
        financial_data = {}
        data_fetcher = StockDataFetcher()
        news_data = data_fetcher.fetch_news_data(symbol)
        financial_data["news"] = news_data
        return json.dumps(financial_data, ensure_ascii=False, indent=2)
    except Exception as e:
        logger.error(f"Error fetching news: {e}")
        return f"Failed to fetch news: {str(e)}"


@mcp.tool(
    name="get_ashare_financial",
    description="獲取A股財務資料",
    tags="工具",
)
def get_ashare_financial(symbol: str) -> str:
    """
    獲取股票財務資料
    Args:
        symbol: A股股票或指數代碼
    """
    try:
        data_fetcher = StockDataFetcher()
        financial_data = data_fetcher.fetch_financial_data(symbol)
        return json.dumps(financial_data, ensure_ascii=False, indent=2)
    except Exception as e:
        logger.error(f"Error fetching financials: {e}")
        return f"Failed to fetch financials: {str(e)}"


def pattern_run(symbol: str, period: str = "1年", save_path: str = "./output") -> str:
    # 初始化各模組
    data_fetcher = StockDataFetcher()
    technical_analyzer = TechnicalAnalyzer()
    visualizer = Visualizer()
    ai_analyzer = AIAnalyzer()

    # 獲取股票資料
    print(f"正在獲取 {symbol} 的歷史資料...")
    stock_data = data_fetcher.fetch_stock_data(symbol, period)

    # 獲取財務與新聞
    print(f"正在獲取 {symbol} 的財務與新聞資料...")
    financial_data = data_fetcher.fetch_financial_data(symbol)
    news_data = data_fetcher.fetch_news_data(symbol)

    # 計算技術指標
    print("正在計算技術指標...")
    indicators = technical_analyzer.calculate_indicators(stock_data)

    # 產生視覺化圖表
    print("正在生成K線圖與技術指標圖...")
    chart_path = visualizer.create_charts(stock_data, indicators, symbol, save_path)

    # AI 分析預測
    print("正在使用AI分析預測未來走勢...")
    analysis_result = ai_analyzer.analyze(
        stock_data, indicators, financial_data, news_data, symbol, save_path
    )

    return analysis_result


if __name__ == "__main__":
    # 與圖片框架一致：mcp 實例來自 server.py
    mcp.run(transport="streamable-http")