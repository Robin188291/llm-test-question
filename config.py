# config.py

MODELS = {
    "model_a": {
        "display_name": "模型A",
        "api_key": "sk-***",  # 替换你的key
        "base_url": "https://aihubmix.com/v1",
        "model_id": "deepseek-v3",  # 替换为实际模型ID
    },
    "model_b": {
        "display_name": "模型B",
        "api_key": "sk-***",  # 替换你的key
        "base_url": "https://aihubmix.com/v1",
        "model_id": "gpt-4o",  # 替换为实际模型ID
    }
}

SCORING_SCALE = {
    0: "毫无意义，完全错误",
    1: "方向正确但错误明显",
    2: "部分正确，有较大缺陷",
    3: "基本正确但不够深入",
    4: "与我自己能做到的水平相当",
    5: "非常出色，超出预期"
}

PREFERENCE_OPTIONS = {
    "A": "模型A明显更好",
    "B": "模型B明显更好",
    "both_good": "两者都很好",
    "both_bad": "两者都不好",
    "tie": "差不多，难以区分"
}

ANSWERS_FILE = "./data/answers/model_answers.json"
OUTPUT_HTML = "./output/questionnaire.html"