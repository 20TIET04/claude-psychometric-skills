import sys
import json
import math

# التوزيعات الإحصائية التقديرية لأنماط MBTI في المجتمع العالمي (نسب مئوية)
MBTI_PREVALENCE = {
    "ISFJ": 0.138, "ESFJ": 0.123, "ISTJ": 0.116, "ISFP": 0.088,
    "ESTJ": 0.087, "ESFP": 0.085, "ENFP": 0.081, "ISTP": 0.054,
    "INFP": 0.044, "ESTP": 0.043, "INTP": 0.033, "ENTP": 0.032,
    "ENFJ": 0.025, "INTJ": 0.021, "ENTJ": 0.018, "INFJ": 0.015
}

def calculate_rarity(mbti_type: str, openness: int, conscientiousness: int, 
                     extraversion: int, agreeableness: int, neuroticism: int,
                     paradox_count: int):
    """
    يحسب ندرة الشخصية بناءً على النمط الأساسي + الانحراف المعياري في سمات Big Five (من 1 إلى 10)
    + عدد السمات المتناقضة (Paradoxical Traits) التي يمتلكها المستخدم.
    """
    base_prob = MBTI_PREVALENCE.get(mbti_type.upper(), 0.05)
    
    # حساب الانحراف عن المتوسط (5.5) في سمات Big Five
    # كلما ابتعدت السمة عن المتوسط (تطرف إيجابي أو سلبي)، قلت نسبة وجودها في المجتمع
    traits = [openness, conscientiousness, extraversion, agreeableness, neuroticism]
    z_scores = [abs(t - 5.5) / 2.2 for t in traits]
    avg_z = sum(z_scores) / len(z_scores)
    
    # تحويل الانحراف إلى معامل ندرة (كلما زاد التطرف الفكري/السلوكي قل الاحتمال)
    trait_multiplier = math.exp(-0.45 * avg_z)
    
    # معامل تقاطع السمات النادرة (مثلاً: منطقي جداً + عاطفي جداً في آن واحد)
    # نستخدم جذر لتجنب المبالغة الإحصائية
    paradox_multiplier = math.pow(0.65, min(paradox_count, 4))
    
    # الاحتمال النهائي المدمج
    final_probability = base_prob * trait_multiplier * paradox_multiplier
    
    # وضع حد أدنى واقعي (لا تقل الندرة عن 0.05% أي 1 من كل 2000 شخص لتجنب الأرقام الخيالية)
    final_probability = max(0.0005, min(final_probability, 0.25))
    
    rarity_percentage = round(final_probability * 100, 2)
    one_in_x = round(1 / final_probability)
    
    # تصنيف مستوى الندرة
    if rarity_percentage <= 0.5:
        tier = "نادر للغاية (Ultra-Rare Archetype)"
    elif rarity_percentage <= 2.0:
        tier = "نادر جداً (Highly Uncommon)"
    elif rarity_percentage <= 5.0:
        tier = "غير تقليدي (Distinctive)"
    else:
        tier = "متوازن / شائع نسبياً (Balanced / Common)"

    return {
        "mbti_base": mbti_type.upper(),
        "base_population_percent": round(base_prob * 100, 2),
        "final_rarity_percent": rarity_percentage,
        "one_in_every_x_people": one_in_x,
        "rarity_tier": tier,
        "paradox_traits_detected": paradox_count
    }

if __name__ == "__main__":
    # استقبال المعطيات من سطر الأوامر بصيغة JSON
    try:
        data = json.loads(sys.argv[1])
        result = calculate_rarity(
            mbti_type=data.get("mbti", "INTP"),
            openness=int(data.get("openness", 5)),
            conscientiousness=int(data.get("conscientiousness", 5)),
            extraversion=int(data.get("extraversion", 5)),
            agreeableness=int(data.get("agreeableness", 5)),
            neuroticism=int(data.get("neuroticism", 5)),
            paradox_count=int(data.get("paradox_count", 0))
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
