<p align="center">
  <img src="https://img.shields.io/badge/MarketLens--CLI-v1.0.0-blue?style=for-the-badge" alt="Version">
  <img src="https://img.shields.io/badge/Python-3.8+-green?style=for-the-badge" alt="Python Version">
  <img src="https://img.shields.io/github/stars/gitstq/MarketLens-CLI?style=for-the-badge" alt="Stars">
  <img src="https://img.shields.io/github/license/gitstq/MarketLens-CLI?style=for-the-badge" alt="License">
  <img src="https://img.shields.io/badge/PRs-Welcome-brightgreen?style=for-the-badge" alt="PRs Welcome">
</p>

<div align="center">

# 📊 MarketLens-CLI

### Terminal Stock Market Dashboard | 终端股票行情看板 | 終端股票行情看板

**Lightweight · Beautiful · Real-time · Zero Config**

[简体中文](#-简体中文) · [繁體中文](#-繁體中文) · [English](#-english)

---

[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://www.buymeacoffee.com/gitstq)

</div>

---

# 🇨🇳 简体中文

<div align="center">

## 🎉 项目介绍

**MarketLens-CLI** 是一款轻量级、美观实用的终端股票与加密货币行情看板工具。它让你无需打开浏览器或复杂的交易软件，直接在命令行中获取实时市场数据、查看价格走势图和技术指标分析。

</div>

### 💡 为什么选择 MarketLens-CLI？

厌倦了在浏览器和终端之间反复切换来查看股票行情？想要一个轻量级、无臃肿功能的命令行工具？MarketLens-CLI 正是为此而生——

- 🚀 **极速启动**：毫秒级响应，无需等待 GUI 加载
- 📊 **实时数据**：直连 Yahoo Finance 数据源，获取最新行情
- 🎨 **终端可视化**：在终端中渲染 K 线图、RSI 图表等视觉元素
- 🔍 **技术分析**：内置 SMA、EMA、RSI、MACD、布林带等常用技术指标
- 🌐 **多市场支持**：同时支持美股、加密货币、全球指数
- 🪶 **极致轻量**：纯 Python 实现，依赖极少，开箱即用

### ✨ 核心特性

| 特性 | 说明 |
|------|------|
| 📈 **实时报价** | 获取任意股票/加密货币的实时价格、涨跌幅、成交量 |
| 🕯️ **K 线图表** | 终端渲染 OHLC 蜡烛图，支持多时间周期 |
| 📉 **技术指标** | SMA、EMA、RSI、MACD、布林带一键计算展示 |
| 📋 **自选列表** | 自定义关注列表，批量查看行情 |
| 🌍 **全球指数** | S&P 500、道琼斯、纳斯达克、日经等一键查看 |
| 🪙 **加密货币** | BTC、ETH、SOL 等主流加密货币支持 |
| 🔍 **智能搜索** | 按名称或代码搜索股票/加密货币 |
| 📤 **数据导出** | 导出为 JSON/CSV 格式 |
| 📺 **仪表盘模式** | 自动刷新的交互式仪表盘 |
| 🎯 **深度分析** | 综合多指标信号分析，辅助决策 |

### 🚀 快速开始

#### 环境要求

- Python 3.8 或更高版本
- pip 包管理器
- 操作系统：Windows / macOS / Linux

#### 一键安装

```bash
# 使用 pip 从 PyPI 安装
pip install marketlens

# 或从源码安装
git clone https://github.com/gitstq/MarketLens-CLI.git
cd MarketLens-CLI
pip install -e .
```

#### 基本使用

```bash
# 查看帮助
marketlens --help

# 获取苹果公司实时股价
marketlens quote AAPL

# 查看自选列表
marketlens watch AAPL,GOOGL,MSFT,AMZN,TSLA

# 查看 K 线图表
marketlens chart AAPL --period 1mo

# 查看加密货币
marketlens crypto BTC,ETH,SOL

# 查看全球指数
marketlens indices

# 搜索股票
marketlens search Apple

# 深度分析
marketlens analyze AAPL --period 1y

# 启动实时仪表盘
marketlens dashboard
```

### 📖 详细使用指南

#### 查看实时报价

```bash
# 美股
marketlens quote AAPL
marketlens quote MSFT
marketlens quote TSLA

# 加密货币（自动识别）
marketlens crypto BTC
marketlens crypto ETH,SOL,XRP

# A 股（使用后缀）
marketlens quote 000300.SS   # 沪深300
marketlens quote 0700.HK     # 腾讯控股
```

#### K 线图表选项

```bash
# 不同时间范围
marketlens chart AAPL --period 5d     # 最近5天
marketlens chart AAPL --period 1mo    # 最近1个月
marketlens chart AAPL --period 6mo    # 最近6个月
marketlens chart AAPL --period 1y     # 最近1年
marketlens chart AAPL --period 5y     # 最近5年

# 自定义图表尺寸
marketlens chart AAPL --width 100 --height 24
```

#### 数据导出

```bash
# 导出为 JSON
marketlens watch AAPL,GOOGL,MSFT --export json

# 导出为 CSV
marketlens chart AAPL --period 1y --export csv
```

### 💡 设计思路与迭代规划

#### 设计理念

- **终端优先**：所有功能在命令行完美呈现，无需 GUI
- **零配置**：安装即用，无需 API Key 或复杂配置
- **本地优先**：数据直连公开 API，不经过中间服务器
- **模块化**：功能模块清晰分离，易于扩展和维护

#### 迭代计划

- [x] v1.0 实时报价、K 线图、技术指标、自选列表
- [ ] v1.1 价格提醒、条件筛选、批量分析（进行中）
- [ ] v1.2 自定义指标公式、回测引擎
- [ ] v2.0 Web UI 界面、REST API 服务
- [ ] v2.1 AI 分析报告集成（GLM-5.1/DeepSeek）

### 📦 打包与部署指南

#### 从源码打包

```bash
# 构建 Wheel 包
pip install build
python -m build

# 生成的包位于 dist/ 目录
```

#### Docker 部署

```dockerfile
FROM python:3.11-slim
RUN pip install marketlens
ENTRYPOINT ["marketlens"]
```

```bash
# 构建并运行
docker build -t marketlens .
docker run -it marketlens quote AAPL
```

#### 兼容环境

- ✅ Windows 10/11（PowerShell、CMD、Windows Terminal）
- ✅ macOS 10.15+（Terminal、iTerm2）
- ✅ Linux（GNOME Terminal、kitty、alacritty）
- ✅ WSL 2
- ⚠️ **需要 True Color 终端支持**以获得最佳显示效果

### 🤝 贡献指南

我们欢迎所有形式的贡献！请遵循以下步骤：

1. 🍴 Fork 本仓库
2. 🌿 创建功能分支：`git checkout -b feature/amazing-feature`
3. 💻 提交更改：`git commit -m 'feat: add amazing feature'`
4. 📤 推送到分支：`git push origin feature/amazing-feature`
5. 🔃 提交 Pull Request

**提交规范**：遵循 [Conventional Commits](https://www.conventionalcommits.org/) 规范

### 📄 开源协议

本项目基于 MIT 协议开源。详情请参阅 [LICENSE](LICENSE) 文件。

---

# 🇨🇳 繁體中文

<div align="center">

## 🎉 專案介紹

**MarketLens-CLI** 是一款輕量級、美觀實用的終端股票與加密貨幣行情看板工具。讓您無需打開瀏覽器或複雜的交易軟體，直接在命令列中獲取即時市場數據、查看價格走勢圖和技術指標分析。

</div>

### 💡 為什麼選擇 MarketLens-CLI？

厭倦了在瀏覽器和終端之間反覆切換來查看股票行情？想要一個輕量級、無臃腫功能的命令列工具？MarketLens-CLI 正是為此而生——

- 🚀 **極速啟動**：毫秒級響應，無需等待 GUI 載入
- 📊 **即時數據**：直連 Yahoo Finance 資料源，獲取最新行情
- 🎨 **終端視覺化**：在終端中渲染 K 線圖、RSI 圖表等視覺元素
- 🔍 **技術分析**：內建 SMA、EMA、RSI、MACD、布林帶等常用技術指標
- 🌐 **多市場支援**：同時支援美股、加密貨幣、全球指數
- 🪶 **極致輕量**：純 Python 實現，依賴極少，開箱即用

### ✨ 核心特性

| 特性 | 說明 |
|------|------|
| 📈 **即時報價** | 獲取任意股票/加密貨幣的即時價格、漲跌幅、成交量 |
| 🕯️ **K 線圖表** | 終端呈現 OHLC 蠟燭圖，支援多種時間週期 |
| 📉 **技術指標** | SMA、EMA、RSI、MACD、布林帶一鍵計算展示 |
| 📋 **自選清單** | 自定義關注清單，批次查看行情 |
| 🌍 **全球指數** | S&P 500、道瓊、那斯達克、日經等一鍵查看 |
| 🪙 **加密貨幣** | BTC、ETH、SOL 等主流加密貨幣支援 |
| 🔍 **智慧搜尋** | 按名稱或代碼搜尋股票/加密貨幣 |
| 📤 **資料匯出** | 匯出為 JSON/CSV 格式 |
| 📺 **儀表板模式** | 自動重新整理的互動式儀表板 |
| 🎯 **深度分析** | 綜合多指標訊號分析，輔助決策 |

### 🚀 快速開始

#### 環境需求

- Python 3.8 或更高版本
- pip 套件管理器
- 作業系統：Windows / macOS / Linux

#### 一鍵安裝

```bash
# 使用 pip 從 PyPI 安裝
pip install marketlens

# 或從原始碼安裝
git clone https://github.com/gitstq/MarketLens-CLI.git
cd MarketLens-CLI
pip install -e .
```

#### 基本使用

```bash
# 查看幫助
marketlens --help

# 獲取蘋果公司即時股價
marketlens quote AAPL

# 查看自選清單
marketlens watch AAPL,GOOGL,MSFT,AMZN,TSLA

# 查看 K 線圖表
marketlens chart AAPL --period 1mo

# 查看加密貨幣
marketlens crypto BTC,ETH,SOL

# 查看全球指數
marketlens indices

# 搜尋股票
marketlens search Apple

# 深度分析
marketlens analyze AAPL --period 1y

# 啟動即時儀表板
marketlens dashboard
```

### 💡 設計思路與迭代規劃

#### 設計理念

- **終端優先**：所有功能在命令列完美呈現，無需 GUI
- **零配置**：安裝即用，無需 API Key 或複雜配置
- **本地優先**：數據直連公開 API，不經過中間伺服器
- **模組化**：功能模組清晰分離，易於擴展和維護

#### 迭代計畫

- [x] v1.0 即時報價、K 線圖、技術指標、自選清單
- [ ] v1.1 價格提醒、條件篩選、批次分析（進行中）
- [ ] v1.2 自定義指標公式、回測引擎
- [ ] v2.0 Web UI 介面、REST API 服務
- [ ] v2.1 AI 分析報告整合（GLM-5.1/DeepSeek）

### 📦 打包與部署指南

#### 從原始碼打包

```bash
# 構建 Wheel 包
pip install build
python -m build

# 生成的包位於 dist/ 目錄
```

#### Docker 部署

```bash
docker build -t marketlens .
docker run -it marketlens quote AAPL
```

### 🤝 貢獻指南

我們歡迎所有形式的貢獻！請遵循以下步驟：

1. 🍴 Fork 本倉庫
2. 🌿 建立功能分支：`git checkout -b feature/amazing-feature`
3. 💻 提交變更：`git commit -m 'feat: add amazing feature'`
4. 📤 推送到分支：`git push origin feature/amazing-feature`
5. 🔃 提交 Pull Request

### 📄 開源協議

本專案基於 MIT 協議開源。詳情請參閱 [LICENSE](LICENSE) 文件。

---

# 🇬🇧 English

<div align="center">

## 🎉 Introduction

**MarketLens-CLI** is a lightweight, beautiful, and practical terminal-based stock and cryptocurrency market dashboard. It lets you view real-time market data, price charts, and technical indicators directly in your terminal — no browser or heavy trading software required.

</div>

### 💡 Why MarketLens-CLI?

Tired of switching between browser tabs and your terminal to check stock prices? Want a lightweight, no-bloat command-line tool? MarketLens-CLI is built exactly for this:

- 🚀 **Lightning Fast**: Millisecond response, no GUI loading time
- 📊 **Real-time Data**: Direct Yahoo Finance integration for live quotes
- 🎨 **Terminal Visualization**: Beautiful OHLC candlestick and RSI charts rendered in terminal
- 🔍 **Technical Analysis**: Built-in SMA, EMA, RSI, MACD, Bollinger Bands indicators
- 🌐 **Multi-Market**: US stocks, cryptocurrencies, and global indices
- 🪶 **Ultra Lightweight**: Pure Python, minimal dependencies, zero config

### ✨ Key Features

| Feature | Description |
|---------|-------------|
| 📈 **Real-time Quotes** | Live prices, changes, and volume for any symbol |
| 🕯️ **Candlestick Charts** | Terminal-rendered OHLC charts with multiple timeframes |
| 📉 **Technical Indicators** | SMA, EMA, RSI, MACD, Bollinger Bands at your fingertips |
| 📋 **Watchlists** | Custom watchlists with batch quote updates |
| 🌍 **Global Indices** | S&P 500, Dow Jones, NASDAQ, Nikkei 225 and more |
| 🪙 **Cryptocurrencies** | BTC, ETH, SOL and major crypto support |
| 🔍 **Smart Search** | Search stocks/crypto by name or ticker symbol |
| 📤 **Data Export** | Export to JSON/CSV format |
| 📺 **Dashboard Mode** | Auto-refreshing interactive dashboard |
| 🎯 **Deep Analysis** | Multi-indicator signal analysis for informed decisions |

### 🚀 Quick Start

#### Prerequisites

- Python 3.8 or higher
- pip package manager
- OS: Windows / macOS / Linux

#### Install

```bash
# Install from PyPI
pip install marketlens

# Or from source
git clone https://github.com/gitstq/MarketLens-CLI.git
cd MarketLens-CLI
pip install -e .
```

#### Basic Usage

```bash
# Show help
marketlens --help

# Get Apple stock quote
marketlens quote AAPL

# View watchlist
marketlens watch AAPL,GOOGL,MSFT,AMZN,TSLA

# View price chart
marketlens chart AAPL --period 1mo

# View cryptocurrencies
marketlens crypto BTC,ETH,SOL

# View market indices
marketlens indices

# Search stocks
marketlens search Apple

# Deep analysis
marketlens analyze AAPL --period 1y

# Launch live dashboard
marketlens dashboard
```

### 📖 Detailed Usage

#### Real-time Quotes

```bash
# US stocks
marketlens quote AAPL
marketlens quote MSFT

# Cryptocurrencies (auto-detected)
marketlens crypto BTC
marketlens crypto ETH,SOL,XRP

# Chinese markets
marketlens quote 000300.SS   # CSI 300
marketlens quote 0700.HK     # Tencent
```

#### Chart Options

```bash
# Different time periods
marketlens chart AAPL --period 5d     # Last 5 days
marketlens chart AAPL --period 1mo    # Last month
marketlens chart AAPL --period 6mo    # Last 6 months
marketlens chart AAPL --period 1y     # Last year
marketlens chart AAPL --period 5y     # Last 5 years

# Custom chart size
marketlens chart AAPL --width 100 --height 24
```

#### Data Export

```bash
# Export as JSON
marketlens watch AAPL,GOOGL,MSFT --export json

# Export as CSV
marketlens chart AAPL --period 1y --export csv
```

### 💡 Design & Roadmap

#### Design Philosophy

- **Terminal-first**: All features beautifully rendered in CLI, no GUI needed
- **Zero config**: Install and use immediately, no API keys required
- **Local-first**: Direct connection to public APIs, no intermediary servers
- **Modular**: Clean separation of concerns, easy to extend

#### Roadmap

- [x] v1.0 Real-time quotes, candlestick charts, indicators, watchlists
- [ ] v1.1 Price alerts, condition filters, batch analysis (in progress)
- [ ] v1.2 Custom indicator formulas, backtesting engine
- [ ] v2.0 Web UI, REST API service
- [ ] v2.1 AI analysis report integration (GLM-5.1/DeepSeek)

### 📦 Build & Deploy

#### Build from Source

```bash
# Build wheel package
pip install build
python -m build

# Output in dist/ directory
```

#### Docker

```dockerfile
FROM python:3.11-slim
RUN pip install marketlens
ENTRYPOINT ["marketlens"]
```

```bash
docker build -t marketlens .
docker run -it marketlens quote AAPL
```

#### Compatibility

- ✅ Windows 10/11 (PowerShell, CMD, Windows Terminal)
- ✅ macOS 10.15+ (Terminal, iTerm2)
- ✅ Linux (GNOME Terminal, kitty, alacritty)
- ✅ WSL 2
- ⚠️ **True Color terminal support recommended** for best visual experience

### 🤝 Contributing

All contributions are welcome! Please follow these steps:

1. 🍴 Fork the repository
2. 🌿 Create a feature branch: `git checkout -b feature/amazing-feature`
3. 💻 Commit changes: `git commit -m 'feat: add amazing feature'`
4. 📤 Push: `git push origin feature/amazing-feature`
5. 🔃 Open a Pull Request

**Commit Convention**: Follow [Conventional Commits](https://www.conventionalcommits.org/)

### 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

---

<p align="center">
  Made with ❤️ by <a href="https://github.com/gitstq">gitstq</a>
  <br>
  <sub>⚠️ Disclaimer: This tool is for informational purposes only. Not financial advice.</sub>
</p>