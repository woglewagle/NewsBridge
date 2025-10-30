from flask import Flask, render_template, jsonify

app = Flask(__name__)

# API: 업소명 리스트 제공 (24개 고정 리스트)
@app.route('/api/store_names')
def api_store_names():
    store_names = [
        "전체요약",
        "커버스토리", 
        "빅카인즈",
        "산업・정책",
        "취재기·제작기",
        "기획연재",
        "지금 언론계에선",
        "미디어포럼",
        "미디어 월드 와이드",
        "집중점검",
        "재단소식",
        "미디어현장",
        "테크",
        "카드뉴스",
        "신문과방송",
        "한국언론진흥재단 소식",
        "독자가 본 언론",
        "미디어비평",
        "신방에서 알려주는",
        "미디어·AI트렌드",
        "미디어 人사이드",
        "미디어 리뷰",
        "글로벌 미디어 현장",
        "아이디어스"
    ]
    return jsonify({'store_names': store_names})

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/health')
def health_check():
    return jsonify({'status': 'healthy', 'message': 'Dashboard is running'})

if __name__ == '__main__':
    print('='*60)
    print('AI News Dashboard Started')
    print('='*60)
    print('URL: http://localhost:5000')
    print('='*60)
    app.run(host='0.0.0.0', port=5000, debug=True)
