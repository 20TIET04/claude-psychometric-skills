import sys
import json

def analyze_deep_profile(data):
    """
    يستقبل 6 مؤشرات نفسية (من 1 إلى 10):
    analytical_depth: العمق التحليلي
    emotional_stability: الاتزان الانفعالي
    autonomy: الاستقلالية الفكرية
    perfectionism: الكمالية والنقد الذاتي
    overthinking: التفكير المفرط والقلق الاستباقي
    social_guard: الحذر الاجتماعي وآليات الدفاع
    """
    # 1. مؤشر القوة والصلابة النفسية (من 100)
    strength_raw = (data["analytical_depth"] * 0.35 + 
                    data["emotional_stability"] * 0.40 + 
                    data["autonomy"] * 0.25)
    psychological_resilience = round(strength_raw * 10, 1)

    # 2. مؤشر عبء نقاط الضعف / النقاط العمياء (من 100)
    blindspot_raw = (data["perfectionism"] * 0.35 + 
                     data["overthinking"] * 0.40 + 
                     data["social_guard"] * 0.25)
    blindspot_load = round(blindspot_raw * 10, 1)

    # 3. نسبة التوازن بين (المنطق / العاطفة)
    logic_weight = data["analytical_depth"] + data["autonomy"]
    emotion_weight = (11 - data["emotional_stability"]) + data["overthinking"]
    total = logic_weight + emotion_weight
    logic_percent = round((logic_weight / total) * 100)
    emotion_percent = 100 - logic_percent

    # 4. تحديد نمط الدفاع النفسي الأساسي
    if data["overthinking"] >= 7 and data["analytical_depth"] >= 7:
        defense_mechanism = "العقلنة والتحليل المفرط (Intellectualization)"
    elif data["social_guard"] >= 7:
        defense_mechanism = "الانسحاب الوقائي وبناء الحواجز (Emotional Detachment)"
    elif data["perfectionism"] >= 7:
        defense_mechanism = "السيطرة والكمالية الصارمة (Over-Control)"
    else:
        defense_mechanism = "المواجهة المرنة والتكيف المباشر (Adaptive Coping)"

    return {
        "psychological_resilience_score": f"{psychological_resilience} / 100",
        "blindspot_vulnerability_score": f"{blindspot_load} / 100",
        "cognitive_balance": f"{logic_percent}% منطقي تحليلي / {emotion_percent}% شعوري حدسي",
        "primary_defense_mechanism": defense_mechanism,
        "core_strengths_metrics": {
            "العمق التحليلي": f"{data['analytical_depth'] * 10}%",
            "الاتزان الانفعالي": f"{data['emotional_stability'] * 10}%",
            "الاستقلالية": f"{data['autonomy'] * 10}%"
        },
        "weakness_risk_metrics": {
            "الكمالية": f"{data['perfectionism'] * 10}%",
            "التفكير المفرط": f"{data['overthinking'] * 10}%",
            "الحذر الدفاعي": f"{data['social_guard'] * 10}%"
        }
    }

if __name__ == "__main__":
    try:
        input_data = json.loads(sys.argv[1])
        print(json.dumps(analyze_deep_profile(input_data), ensure_ascii=False, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
