from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, Dict, Any
import uuid
import random
import os
import requests
from dotenv import load_dotenv

load_dotenv()

DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
BASE_URL = "https://api.deepseek.com/v1/chat/completions"

def call_deepseek_api(system_prompt, user_prompt, temperature=0.95):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}"
    }
    
    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "temperature": temperature,
        "max_tokens": 600
    }
    
    try:
        response = requests.post(BASE_URL, headers=headers, json=data, timeout=30)
        response.raise_for_status()
        result = response.json()
        return result["choices"][0]["message"]["content"].strip()
    except Exception as e:
        print(f"DeepSeek API调用失败: {e}")
        raise

app = FastAPI(title="22岁·100万 - 人生模拟器")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002", "http://localhost:3003"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

simulation_store = {}

class DecisionInput(BaseModel):
    content: str
    age: Optional[int] = None
    city: Optional[str] = None
    personality: Optional[str] = None
    risk_preference: Optional[int] = None
    main_choice: Optional[str] = None
    sub_choice: Optional[str] = None

class SimulationRequest(BaseModel):
    username: str
    decision: DecisionInput

class SimulationResponse(BaseModel):
    timeline_id: str
    message: str

CHOICE_CONFIGS = {
    "study_abroad": {
        "risk": 0.4,
        "reward": 0.8,
        "base_income": 15000,
        "name": "出国留学",
        "usa": {"risk": 0.5, "reward": 0.9, "bonus": "硅谷工作机会", "name": "美国"},
        "uk": {"risk": 0.35, "reward": 0.75, "bonus": "伦敦金融城", "name": "英国"},
        "canada": {"risk": 0.3, "reward": 0.7, "bonus": "移民加分", "name": "加拿大"},
        "australia": {"risk": 0.35, "reward": 0.72, "bonus": "阳光海岸", "name": "澳大利亚"},
        "japan": {"risk": 0.4, "reward": 0.78, "bonus": "动漫产业", "name": "日本"},
        "germany": {"risk": 0.25, "reward": 0.68, "bonus": "免费教育", "name": "德国"},
    },
    "start_business": {
        "risk": 0.85,
        "reward": 0.95,
        "base_income": 8000,
        "name": "自主创业",
        "tech": {"risk": 0.95, "reward": 1.0, "bonus": "独角兽梦想", "name": "科技公司"},
        "cafe": {"risk": 0.7, "reward": 0.75, "bonus": "文艺生活", "name": "咖啡馆"},
        "ecommerce": {"risk": 0.8, "reward": 0.85, "bonus": "直播带货", "name": "电商"},
        "content": {"risk": 0.75, "reward": 0.88, "bonus": "网红之路", "name": "内容创作"},
        "education": {"risk": 0.65, "reward": 0.8, "bonus": "桃李满天下", "name": "教育"},
        "service": {"risk": 0.7, "reward": 0.82, "bonus": "专业口碑", "name": "服务业"},
    },
    "invest": {
        "risk": 0.6,
        "reward": 0.75,
        "base_income": 12000,
        "name": "投资理财",
        "stocks": {"risk": 0.8, "reward": 0.85, "bonus": "牛熊轮回", "name": "股票"},
        "real_estate": {"risk": 0.5, "reward": 0.7, "bonus": "房价上涨", "name": "房地产"},
        "startups": {"risk": 0.95, "reward": 0.98, "bonus": "天使回报", "name": "天使投资"},
        "bonds": {"risk": 0.15, "reward": 0.5, "bonus": "稳健增值", "name": "债券"},
        "crypto": {"risk": 0.98, "reward": 1.0, "bonus": "一夜暴富", "name": "加密货币"},
        "yourself": {"risk": 0.2, "reward": 0.85, "bonus": "自我成长", "name": "投资自己"},
    },
    "work": {
        "risk": 0.2,
        "reward": 0.6,
        "base_income": 18000,
        "name": "进入职场",
        "tech_company": {"risk": 0.3, "reward": 0.75, "bonus": "大厂光环", "name": "科技公司"},
        "finance": {"risk": 0.25, "reward": 0.7, "bonus": "金领阶层", "name": "金融机构"},
        "state_owned": {"risk": 0.05, "reward": 0.45, "bonus": "铁饭碗", "name": "国企"},
        "startup": {"risk": 0.5, "reward": 0.8, "bonus": "期权激励", "name": "创业公司"},
        "foreign": {"risk": 0.2, "reward": 0.65, "bonus": "国际化", "name": "外企"},
        "freelance": {"risk": 0.4, "reward": 0.68, "bonus": "自由职业", "name": "自由职业"},
    },
    "buy_house": {
        "risk": 0.55,
        "reward": 0.65,
        "base_income": 15000,
        "name": "买房定居",
        "beijing": {"risk": 0.7, "reward": 0.75, "bonus": "首都资源", "name": "北京"},
        "shanghai": {"risk": 0.65, "reward": 0.72, "bonus": "魔都魅力", "name": "上海"},
        "shenzhen": {"risk": 0.6, "reward": 0.7, "bonus": "特区速度", "name": "深圳"},
        "hangzhou": {"risk": 0.5, "reward": 0.65, "bonus": "电商之都", "name": "杭州"},
        "chengdu": {"risk": 0.4, "reward": 0.58, "bonus": "安逸生活", "name": "成都"},
        "hometown": {"risk": 0.2, "reward": 0.55, "bonus": "家人陪伴", "name": "家乡"},
    },
    "gap_year": {
        "risk": 0.35,
        "reward": 0.7,
        "base_income": 10000,
        "name": "间隔年",
        "travel": {"risk": 0.4, "reward": 0.75, "bonus": "环球视野", "name": "旅行"},
        "volunteer": {"risk": 0.25, "reward": 0.65, "bonus": "心灵成长", "name": "志愿者"},
        "learn_skill": {"risk": 0.2, "reward": 0.8, "bonus": "技能提升", "name": "学习技能"},
        "write": {"risk": 0.35, "reward": 0.7, "bonus": "文字力量", "name": "写作"},
        "family": {"risk": 0.15, "reward": 0.6, "bonus": "亲情无价", "name": "陪伴家人"},
        "explore": {"risk": 0.3, "reward": 0.72, "bonus": "发现自我", "name": "探索"},
    },
}

def get_choice_name(main_choice, sub_choice):
    config = CHOICE_CONFIGS.get(main_choice, {})
    main_name = config.get("name", main_choice)
    sub_config = config.get(sub_choice, {})
    sub_name = sub_config.get("name", sub_choice)
    return main_name, sub_name

async def generate_ai_narrative(main_choice, sub_choice, branch, time_point, personality, risk_preference):
    import time
    random_seed = int(time.time() * 1000000) % 1000000
    
    main_name, sub_name = get_choice_name(main_choice, sub_choice)
    
    branch_desc = {
        "best": "人生赢家线——一切都往最好的方向发展，获得超乎想象的成功",
        "normal": "平稳发展线——有得有失，平平稳稳度过一生",
        "worst": "命运谷底线——遭遇各种挫折和困难，跌入人生低谷"
    }
    
    time_point_desc = {
        "initial": "22岁，刚刚做出决定的那一刻",
        "1m": "做出决定后1个月",
        "1y": "做出决定后1年",
        "3y": "做出决定后3年",
        "5y": "做出决定后5年",
        "10y": "做出决定后10年"
    }
    
    personality_desc = {
        "aggressive": "性格激进，喜欢冒险，追求高风险高回报",
        "balanced": "性格平衡，稳中求进，既不冒进也不保守",
        "conservative": "性格保守，厌恶风险，追求稳定安全"
    }
    
    random_tips = [
        "加入一些意外的转折",
        "创造一个令人难忘的场景",
        "加入一些具体的数字和细节",
        "让人物有独特的个性",
        "加入一些情感冲突",
        "创造一个让人印象深刻的结尾"
    ]
    random_tip = random.choice(random_tips)
    
    system_prompt = f"""你是一个擅长讲故事的人生模拟器。请根据用户的选择，创作一个生动、详细、有代入感的故事片段。

要求：
1. 故事要真实、有细节、有情感
2. 包含具体的场景描写、人物对话、内心活动
3. 字数控制在200-400字之间
4. 语言要口语化，有代入感
5. 严格按照时间点来写，不要跨越时间
6. 不要输出任何多余的格式，只输出故事内容
7. {random_tip}
8. 随机种子：{random_seed}（确保每次故事都不同）
9. **至关重要**：必须使用第一人称"我"来讲述故事，主人公永远是"我"，不要使用其他人称代词如"他"、"她"、"小明"等名字"""

    prompt = f"""请创作一个关于"22岁，100万，人生选择"的全新故事片段。

基本信息：
- 主选择：{main_name}
- 具体方向：{sub_name}
- 人物性格：{personality_desc.get(personality, personality_desc['balanced'])}
- 风险偏好：{risk_preference}分（0-100，越高越激进）
- 命运线类型：{branch_desc.get(branch, branch_desc['normal'])}
- 时间点：{time_point_desc.get(time_point, time_point_desc['initial'])}

请创作这个时间点的全新故事片段，要包含：
- 具体的场景描写
- 人物的感受和想法
- 具体的细节（钱、工作、生活状态等）
- 符合该命运线的走向
- 加入一些独特的、让人意想不到的细节

⚠️ 极端重要：全程使用第一人称"我"来讲述，主人公就是"我"，不要用任何其他人称或名字！

这是第{random_seed}次生成，请确保这次的故事和之前完全不同！

只输出故事内容，不要其他文字。"""

    try:
        print(f"🤖 AI正在生成故事: {main_choice}/{sub_choice} - {branch} - {time_point}")
        story = call_deepseek_api(system_prompt, prompt, temperature=0.95)
        print(f"✅ AI故事生成完成 ({len(story)} 字)")
        return story
    except Exception as e:
        print(f"AI生成失败: {e}")
        fallback_narratives = {
            "best": {
                "initial": "22岁的夏天，你站在人生的十字路口，手里攥着100万，眼中闪烁着对未来的无限憧憬。这不仅是一笔钱，这是改变命运的钥匙。深吸一口气，你做出了决定...",
                "1m": "第一个月，一切都在往最好的方向发展！你感到前所未有的自信，运气好到爆棚！",
                "1y": "一年过去了，你已经成为同龄人中的佼佼者！当初的选择是多么正确！",
                "3y": "三年时光，你已经站在了很多人一辈子都达不到的高度！",
                "5y": "五年了，你的故事正在成为传奇！你不仅改变了自己的命运，还影响了很多人！",
                "10y": "十年一梦，恍如隔世。你站在人生的巅峰回望，那个22岁的年轻人或许无法想象今天的成就。"
            },
            "normal": {
                "initial": "22岁，100万，一个普通的选择，一段平凡的人生旅程开始了...",
                "1m": "第一个月，有小确幸也有小烦恼，生活波澜不惊地继续着。",
                "1y": "一年过去了，有进步但也有遗憾，生活在慢慢变好。",
                "3y": "三年时光，你从新人变成了老手。没有大富大贵，但也还算稳定。",
                "5y": "五年了，你成了大家口中的'靠谱人士'。有房有车，家庭和睦。",
                "10y": "十年回首，你走过了一条最安稳的路。没有传奇，但每一天都很踏实。"
            },
            "worst": {
                "initial": "22岁，100万，命运似乎在一开始就埋下了隐忧...",
                "1m": "仅仅一个月，问题就开始浮现！压力让你夜不能寐。",
                "1y": "一年了，你的人生跌入谷底！财务危机、信任破裂、身心俱疲。",
                "3y": "三年过去了，你付出了惨痛的代价。健康亮起红灯，积蓄所剩无几。",
                "5y": "五年了，这是一个沉重的教训。你失去了很多，但也学会了很多。",
                "10y": "十年后回看，这个决定改变了你的人生轨迹，虽然是以最痛苦的方式。"
            }
        }
        return fallback_narratives.get(branch, {}).get(time_point, "时间在流逝...")

def generate_state(base_income, risk, reward, branch, tp_index, main_choice=None):
    time_multipliers = {
        0: 1.0,
        1: 1.2,
        2: 2.0,
        3: 4.0,
        4: 8.0,
        5: 20.0
    }
    tm = time_multipliers.get(tp_index, 1.0)
    
    if branch == "best":
        if main_choice == "start_business":
            income = [8000, 25000, 80000, 500000, 2000000, 8000000][tp_index]
            cash = [950000, 2000000, 8000000, 50000000, 200000000, 800000000][tp_index]
            debt = 0
        elif main_choice == "invest":
            income = [15000, 50000, 200000, 800000, 3000000, 10000000][tp_index]
            cash = [980000, 3000000, 15000000, 60000000, 250000000, 1200000000][tp_index]
            debt = 0
        elif main_choice == "study_abroad":
            income = [5000, 30000, 80000, 200000, 400000, 800000][tp_index]
            cash = [600000, 300000, 800000, 3000000, 8000000, 25000000][tp_index]
            debt = [400000, 200000, 0, 0, 0, 0][tp_index]
        elif main_choice == "buy_house":
            income = [18000, 25000, 35000, 50000, 70000, 100000][tp_index]
            cash = [50000, 150000, 400000, 1000000, 2500000, 8000000][tp_index]
            debt = [950000, 1800000, 1500000, 1000000, 500000, 0][tp_index]
        elif main_choice == "work":
            income = [20000, 35000, 60000, 100000, 150000, 250000][tp_index]
            cash = [980000, 1500000, 3000000, 6000000, 12000000, 25000000][tp_index]
            debt = 0
        else:
            income = [12000, 25000, 50000, 100000, 200000, 400000][tp_index]
            cash = [900000, 1200000, 2500000, 6000000, 15000000, 40000000][tp_index]
            debt = 0
        
        stress_var = max(15, min(60, 55 - tp_index * 6))
        happiness_var = min(98, 60 + tp_index * 7)
        family_var = min(98, 65 + tp_index * 5)
        social_var = min(98, 55 + tp_index * 7)
    
    elif branch == "worst":
        if main_choice == "start_business":
            income = [5000, 3000, 0, 2000, 5000, 12000][tp_index]
            cash = [800000, 300000, 50000, 8000, 30000, 80000][tp_index]
            debt = [200000, 800000, 1500000, 2000000, 1800000, 1200000][tp_index]
        elif main_choice == "invest":
            income = [8000, 5000, 2000, 3000, 6000, 10000][tp_index]
            cash = [600000, 200000, 50000, 10000, 20000, 50000][tp_index]
            debt = [400000, 900000, 1500000, 1200000, 800000, 400000][tp_index]
        elif main_choice == "study_abroad":
            income = [4000, 6000, 8000, 10000, 12000, 15000][tp_index]
            cash = [500000, 200000, 80000, 30000, 50000, 100000][tp_index]
            debt = [500000, 800000, 1200000, 1000000, 700000, 400000][tp_index]
        elif main_choice == "buy_house":
            income = [15000, 12000, 8000, 6000, 8000, 12000][tp_index]
            cash = [20000, 10000, 5000, 8000, 15000, 30000][tp_index]
            debt = [1500000, 2500000, 3000000, 2800000, 2200000, 1500000][tp_index]
        elif main_choice == "work":
            income = [12000, 8000, 5000, 6000, 8000, 12000][tp_index]
            cash = [800000, 500000, 200000, 100000, 150000, 250000][tp_index]
            debt = [200000, 400000, 600000, 500000, 300000, 150000][tp_index]
        else:
            income = [5000, 3000, 4000, 6000, 8000, 12000][tp_index]
            cash = [600000, 200000, 80000, 30000, 50000, 100000][tp_index]
            debt = [400000, 800000, 1200000, 1000000, 700000, 400000][tp_index]
        
        stress_var = min(98, 45 + tp_index * 10)
        happiness_var = max(10, 55 - tp_index * 7)
        family_var = max(15, 60 - tp_index * 6)
        social_var = max(15, 50 - tp_index * 5)
    
    else:
        if main_choice == "start_business":
            income = [12000, 20000, 35000, 60000, 90000, 150000][tp_index]
            cash = [850000, 1200000, 2000000, 4000000, 7000000, 15000000][tp_index]
            debt = [150000, 300000, 200000, 100000, 50000, 0][tp_index]
        elif main_choice == "invest":
            income = [15000, 25000, 40000, 70000, 110000, 180000][tp_index]
            cash = [900000, 1500000, 2800000, 5000000, 9000000, 18000000][tp_index]
            debt = [100000, 200000, 150000, 80000, 30000, 0][tp_index]
        elif main_choice == "study_abroad":
            income = [8000, 20000, 40000, 70000, 100000, 150000][tp_index]
            cash = [550000, 400000, 800000, 1800000, 3500000, 7000000][tp_index]
            debt = [450000, 600000, 400000, 200000, 80000, 0][tp_index]
        elif main_choice == "buy_house":
            income = [16000, 22000, 30000, 42000, 58000, 80000][tp_index]
            cash = [80000, 200000, 500000, 1200000, 2200000, 4500000][tp_index]
            debt = [1200000, 1800000, 1500000, 1000000, 600000, 200000][tp_index]
        elif main_choice == "work":
            income = [18000, 26000, 38000, 55000, 78000, 120000][tp_index]
            cash = [920000, 1600000, 2800000, 4800000, 8000000, 15000000][tp_index]
            debt = [80000, 150000, 100000, 50000, 20000, 0][tp_index]
        else:
            income = [10000, 18000, 30000, 50000, 75000, 120000][tp_index]
            cash = [800000, 1300000, 2200000, 4000000, 7000000, 13000000][tp_index]
            debt = [200000, 350000, 280000, 150000, 70000, 0][tp_index]
        
        stress_var = max(25, min(80, 45 + tp_index * 4))
        happiness_var = max(30, min(85, 50 + tp_index * 5))
        family_var = max(35, min(88, 60 + tp_index * 4))
        social_var = max(30, min(85, 52 + tp_index * 5))
    
    stress_var = max(10, min(98, stress_var + (random.random() - 0.5) * 8))
    happiness_var = max(10, min(98, happiness_var + (random.random() - 0.5) * 8))
    family_var = max(10, min(98, family_var + (random.random() - 0.5) * 6))
    social_var = max(10, min(98, social_var + (random.random() - 0.5) * 6))
    
    income = int(income * (0.9 + random.random() * 0.2))
    cash = int(cash * (0.85 + random.random() * 0.3))
    debt = int(debt * (0.9 + random.random() * 0.2))
    
    return {
        "career": {
            "income": income,
            "position": "发展中",
            "growthRate": reward
        },
        "finance": {
            "cash": cash,
            "debt": debt
        },
        "mental": {
            "stress": int(stress_var),
            "happiness": int(happiness_var)
        },
        "relationships": {
            "familySupport": int(family_var),
            "socialCircle": int(social_var)
        },
        "riskLevel": int(risk * 100)
    }

@app.get("/")
async def root():
    return {"message": "22岁·100万 - 人生模拟器 API"}

@app.post("/api/simulate", response_model=SimulationResponse)
async def simulate(request: SimulationRequest):
    timeline_id = str(uuid.uuid4())
    simulation_store[timeline_id] = request
    return SimulationResponse(
        timeline_id=timeline_id,
        message="Simulation created"
    )

@app.get("/api/timeline/{timeline_id}")
async def get_timeline(timeline_id: str):
    request = simulation_store.get(timeline_id, None)
    
    main_choice = request.decision.main_choice if request else "study_abroad"
    sub_choice = request.decision.sub_choice if request else "usa"
    personality = request.decision.personality if request and request.decision.personality else "balanced"
    risk_preference = request.decision.risk_preference if request and request.decision.risk_preference else 50
    
    config = CHOICE_CONFIGS.get(main_choice, CHOICE_CONFIGS["study_abroad"])
    sub_config = config.get(sub_choice, {})
    
    risk = config["risk"] * 0.7 + sub_config.get("risk", 0.5) * 0.3
    reward = config["reward"] * 0.7 + sub_config.get("reward", 0.5) * 0.3
    base_income = config["base_income"]
    
    if request and request.decision.risk_preference:
        risk_factor = request.decision.risk_preference / 100.0
        risk = risk * 0.6 + risk_factor * 0.4
    
    sample_state = {
        "career": {"income": base_income, "position": "22岁·100万", "growthRate": 0.1},
        "finance": {"cash": 1000000, "debt": 0},
        "mental": {"stress": 50, "happiness": 70},
        "relationships": {"familySupport": 70, "socialCircle": 60},
        "riskLevel": 50
    }
    
    success_prob = int(50 + (reward - risk) * 70)
    success_prob = max(5, min(95, success_prob))
    collapse_prob = 100 - success_prob
    
    bonus_text = sub_config.get("bonus", "")
    summary = f"22岁，100万，你的选择：{bonus_text if bonus_text else main_choice}。三条命运线正在展开..."
    
    timeline = {
        "id": timeline_id,
        "decision_id": str(uuid.uuid4()),
        "success_probability": success_prob,
        "collapse_probability": collapse_prob,
        "summary": summary
    }
    
    states = []
    branch_list = ["normal", "worst", "best"]
    tp_list = ["initial", "1m", "1y", "3y", "5y", "10y"]
    
    for branch in branch_list:
        for idx, tp in enumerate(tp_list):
            if tp == "initial":
                state_json = sample_state
                narrative_text = "22岁，本科毕业，100万在手，站在人生的十字路口，命运在这里开始分叉..."
            else:
                state_json = generate_state(base_income, risk, reward, branch, idx, main_choice)
                narrative_text = await generate_ai_narrative(main_choice, sub_choice, branch, tp, personality, risk_preference)
            
            states.append({
                "id": str(uuid.uuid4()),
                "timeline_id": timeline_id,
                "branch_type": branch,
                "time_point": tp,
                "state_json": state_json,
                "narrative_text": narrative_text
            })
    
    return {"timeline": timeline, "states": states}

@app.get("/api/timeline/{timeline_id}/branches")
async def get_timeline_branches(timeline_id: str):
    sample_state = {
        "career": {"income": 20000, "position": "创业者", "growthRate": 0.1},
        "finance": {"cash": 80000, "debt": 20000},
        "mental": {"stress": 65, "happiness": 55},
        "relationships": {"familySupport": 70, "socialCircle": 50},
        "riskLevel": 60
    }
    
    branches = {}
    branch_types = ["normal", "worst", "best"]
    time_points = ["initial", "1m", "1y", "3y", "5y", "10y"]
    
    for branch in branch_types:
        branches[branch] = []
        for tp in time_points:
            branches[branch].append({
                "id": str(uuid.uuid4()),
                "timeline_id": timeline_id,
                "branch_type": branch,
                "time_point": tp,
                "state_json": sample_state,
                "narrative_text": branch + " branch at " + tp
            })
    
    return branches

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8020)
