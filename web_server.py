from flask import Flask, jsonify, send_file, render_template_string
import subprocess
import json
import os
from datetime import datetime

app = Flask(__name__)

HTML_TEMPLATE = '''
<!DOCTYPE html>
<html>
<head>
    <title>股票分析报告</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 20px; }
        h1 { color: #333; }
        .report { border: 1px solid #ddd; padding: 15px; margin: 10px 0; border-radius: 5px; }
        .positive { color: green; }
        .negative { color: red; }
        .ticker { font-weight: bold; font-size: 1.2em; }
        .price { font-size: 1.5em; }
        button { padding: 10px 20px; background: #007bff; color: white; border: none; border-radius: 5px; cursor: pointer; }
        button:hover { background: #0056b3; }
    </style>
</head>
<body>
    <h1>📈 股票分析报告</h1>
    
    <button onclick="runAnalysis()">运行分析</button>
    <div id="result"></div>
    
    <h2>最新报告</h2>
    <div id="reports">
        {% for report in reports %}
        <div class="report">
            <div class="ticker">{{ report.ticker }}</div>
            <div class="price">${{ "%.2f"|format(report.current_price) }}</div>
            <div class="{{ 'positive' if report.price_change_percent > 0 else 'negative' }}">
                {{ "%+.2f"|format(report.price_change_percent) }}%
            </div>
            <div>分析时间: {{ report.analysis_date }}</div>
        </div>
        {% endfor %}
    </div>
    
    <script>
    function runAnalysis() {
        document.getElementById('result').innerHTML = '正在分析...';
        fetch('/run-analysis')
            .then(response => response.json())
            .then(data => {
                document.getElementById('result').innerHTML = '分析完成! 刷新页面查看结果';
                setTimeout(() => location.reload(), 2000);
            });
    }
    </script>
</body>
</html>
'''

@app.route('/')
def index():
    """主页"""
    # 读取最新报告
    reports = []
    if os.path.exists('reports'):
        json_files = [f for f in os.listdir('reports') if f.endswith('.json')]
        if json_files:
            latest = max(json_files)
            with open(f'reports/{latest}', 'r') as f:
                data = json.load(f)
                reports = data.get('reports', [])[:10]  # 只显示前10个
    
    return render_template_string(HTML_TEMPLATE, reports=reports)

@app.route('/run-analysis')
def run_analysis():
    """运行分析"""
    try:
        # 运行分析脚本
        result = subprocess.run(['python', 'stock_analysis.py'], 
                              capture_output=True, text=True)
        
        return jsonify({
            'success': result.returncode == 0,
            'output': result.stdout,
            'error': result.stderr
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/reports')
def list_reports():
    """列出所有报告"""
    reports = []
    if os.path.exists('reports'):
        for file in os.listdir('reports'):
            if file.endswith('.json'):
                reports.append({
                    'name': file,
                    'path': f'/reports/{file}',
                    'size': os.path.getsize(f'reports/{file}')
                })
    
    return jsonify(reports)

@app.route('/reports/<filename>')
def get_report(filename):
    """获取报告文件"""
    return send_file(f'reports/{filename}')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
