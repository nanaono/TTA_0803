from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def calculate_bmi_details(height_cm, weight_kg):
    """
    키(cm)와 몸무게(kg)를 입력받아 BMI 수치, 판정 결과, 정상 체중 범위 및 조언을 반환하는 함수
    """
    try:
        height_cm = float(height_cm)
        weight_kg = float(weight_kg)
    except (ValueError, TypeError):
        return {"error": "키와 몸무게는 올바른 숫자여야 합니다."}

    if height_cm <= 0 or height_cm > 300:
        return {"error": "올바른 키(1 ~ 300 cm)를 입력해 주세요."}
    
    if weight_kg <= 0 or weight_kg > 500:
        return {"error": "올바른 몸무게(1 ~ 500 kg)를 입력해 주세요."}

    height_m = height_cm / 100.0
    bmi = round(weight_kg / (height_m ** 2), 1)

    # 대한비만학회(KSSO) 체질량지수 기준
    if bmi < 18.5:
        category = "저체중"
        color = "#3b82f6"  # Blue
        badge_class = "underweight"
        description = "체중이 정상보다 적게 나가는 상태입니다. 균형 잡힌 영양 섭취와 근력 운동이 권장됩니다."
        gauge_percent = max(5, min(25, (bmi / 18.5) * 25))
    elif 18.5 <= bmi < 23.0:
        category = "정상"
        color = "#10b981"  # Emerald Green
        badge_class = "normal"
        description = "건강하고 이상적인 체중 상태입니다. 현재의 건강한 식습관과 운동 루틴을 유지하세요!"
        gauge_percent = 25 + ((bmi - 18.5) / (23.0 - 18.5)) * 25
    elif 23.0 <= bmi < 25.0:
        category = "과체중 (비만 전단계)"
        color = "#f59e0b"  # Amber
        badge_class = "overweight"
        description = "정상 범위를 살짝 초과한 상태입니다. 유산소 운동과 식단 관리를 통해 정상 체중 유지를 추천합니다."
        gauge_percent = 50 + ((bmi - 23.0) / (25.0 - 23.0)) * 15
    elif 25.0 <= bmi < 30.0:
        category = "1단계 비만"
        color = "#f97316"  # Orange
        badge_class = "obesity1"
        description = "경도 비만 상태입니다. 규칙적인 운동과 체중 관리 프로그램으로 건강 위험 요소를 줄이세요."
        gauge_percent = 65 + ((bmi - 25.0) / (30.0 - 25.0)) * 20
    else:
        category = "2단계 이상 고도비만"
        color = "#ef4444"  # Red
        badge_class = "obesity2"
        description = "고도 비만 상태로 적극적인 생활 습관 개선 및 전문적인 체중 관리가 필요합니다."
        gauge_percent = min(100, 85 + ((bmi - 30.0) / 10.0) * 15)

    # 적정 체중 범위 계산 (BMI 18.5 ~ 22.9 기준)
    min_normal_weight = round(18.5 * (height_m ** 2), 1)
    max_normal_weight = round(22.9 * (height_m ** 2), 1)

    return {
        "success": True,
        "height": height_cm,
        "weight": weight_kg,
        "bmi": bmi,
        "category": category,
        "color": color,
        "badge_class": badge_class,
        "description": description,
        "gauge_percent": round(gauge_percent, 1),
        "ideal_weight_range": f"{min_normal_weight} kg ~ {max_normal_weight} kg"
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/bmi', methods=['POST'])
def api_bmi():
    data = request.get_json(silent=True)
    if not data:
        data = request.form
    
    height = data.get('height')
    weight = data.get('weight')

    result = calculate_bmi_details(height, weight)
    if "error" in result:
        return jsonify({"success": False, "error": result["error"]}), 400
    
    return jsonify(result)

if __name__ == '__main__':
    print("[Flask Server] Starting BMI Calculator on http://127.0.0.1:5000 ...")
    app.run(host='0.0.0.0', port=5000, debug=True)

