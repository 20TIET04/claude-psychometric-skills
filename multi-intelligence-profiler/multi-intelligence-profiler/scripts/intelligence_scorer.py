import sys
import json
import math

def normal_cdf(x, mean=100, std=15):
    """يحسب النسبة المئوية (Percentile) بناءً على التوزيع الطبيعي القياسي"""
    z = (x - mean) / std
    return round(0.5 * (1 + math.erf(z / math.sqrt(2))) * 100, 1)

def raw_to_standard_score(sub_scores):
    """يحول 3 تقييمات فرعية (من 1 إلى 10) إلى درجة معيارية (من 70 إلى 145)"""
    avg = sum(sub_scores) / len(sub_scores)  # المتوسط من 1 إلى 10
    # تحويل خطي مع انحراف معياري واقعي (متوسط 5.5 يعادل 100)
    standard = 100 + ((avg - 5.5) / 4.5) * 42
    return round(max(70, min(145, standard)))

def evaluate_intelligences(data):
    # 1. حساب IQ (الاستدلال المنطقي، التجريد وحل المشكلات، المرونة اللغوية والذهنية)
    iq_subs = [data["logic"], data["problem_solving"], data["verbal_flexibility"]]
    iq_score = raw_to_standard_score(iq_subs)
    iq_percentile = normal_cdf(iq_score)

    # 2. حساب EQ (الوعي الذاتي، التنظيم الانفعالي، التحفيز والمرونة النفسية)
    eq_subs = [data["self_awareness"], data["emotional_regulation"], data["resilience"]]
    eq_score = raw_to_standard_score(eq_subs)
    eq_percentile = normal_cdf(eq_score)

    # 3. حساب SQ (التعاطف الإدراكي، اللباقة التفاعلية، الوعي السياقي الاجتماعي)
    sq_subs = [data["cognitive_empathy"], data["social_tact"], data["contextual_awareness"]]
    sq_score = raw_to_standard_score(sq_subs)
    sq_percentile = normal_cdf(sq_score)

    # حساب المؤشر المركب ومعامل التوازن
    scores = [iq_score, eq_score, sq_score]
    composite_index = round(sum(scores) / 3, 1)
    spread = max(scores) - min(scores)
    
    if spread <= 8:
        balance_status = "متوازن للغاية (Synergistic Balance)"
    elif spread <= 18:
        balance_status = "توازن جيد مع ميل واضح (Focused Strength)"
    else:
        balance_status = "تباين حاد / ذكاء غير متماثل (Asymmetric Profile)"

    dominant = max([("IQ (الذكاء المعرفي)", iq_score), 
                    ("EQ (الذكاء العاطفي)", eq_score), 
                    ("SQ (الذكاء الاجتماعي)", sq_score)], key=lambda x: x[1])[0]

    return {
        "IQ": {"score": iq_score, "percentile": f"أعلى من {iq_percentile}% من السكان"},
        "EQ": {"score": eq_score, "percentile": f"أعلى من {eq_percentile}% من السكان"},
        "SQ": {"score": sq_score, "percentile": f"أعلى من {sq_percentile}% من السكان"},
        "composite_index": composite_index,
        "dominant_intelligence": dominant,
        "balance_profile": balance_status,
        "score_spread": spread
    }

if __name__ == "__main__":
    try:
        input_data = json.loads(sys.argv[1])
        print(json.dumps(evaluate_intelligences(input_data), ensure_ascii=False, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
