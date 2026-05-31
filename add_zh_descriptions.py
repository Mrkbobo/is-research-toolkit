#!/usr/bin/env python3
"""Add Chinese descriptions to all variables"""
import json

# Load existing data
with open('theory_relationship_db.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# Chinese explanations for variables
VARIABLE_ZH = {
    # Performance related
    "performance": "绩效/表现 - 用户或组织使用信息系统后的实际工作成果或表现",
    "productivity": "生产力 - 使用技术后的工作产出效率",
    
    # Trust related
    "trust": "信任 - 用户对系统、平台或服务提供方的信赖程度",
    "trusting beliefs": "信任信念 - 对对方能力、善意、诚信的主观判断",
    "perceived risk": "感知风险 - 用户对使用某技术可能带来负面后果的预期",
    "perceived security": "感知安全性 - 用户认为系统保护其数据和隐私的能力",
    "perceived privacy": "感知隐私 - 用户对个人信息被保护程度的主观感受",
    "perceived transparency": "感知透明度 - 用户认为系统运作过程公开可见的程度",
    
    # Innovation & Adoption
    "innovation": "创新 - 新技术、新方法或新理念的引入与应用",
    "adoption": "采纳 - 用户决定开始使用某项技术或系统",
    "digital transformation": "数字化转型 - 组织利用数字技术根本性改变业务模式",
    "network effects": "网络效应 - 用户越多，平台对每个用户的价值越大",
    
    # Complexity & Fit
    "complexity": "复杂性 - 技术或任务的难易程度",
    "task technology fit": "任务技术匹配 - 技术功能与任务需求的契合程度",
    "compatibility": "兼容性 - 新技术与现有价值观、需求和经验的一致程度",
    
    # Satisfaction & Quality
    "satisfaction": "满意度 - 用户对系统或服务的整体满意程度",
    "user satisfaction": "用户满意度 - 用户对信息系统使用体验的评价",
    "job satisfaction": "工作满意度 - 员工对工作本身及环境的满意程度",
    "confirmation": "确认/期望确认 - 实际体验与使用前预期的吻合程度",
    "information quality": "信息质量 - 系统输出信息的准确性、完整性、及时性",
    "system quality": "系统质量 - 系统本身的可靠性、响应速度、易用性",
    "service quality": "服务质量 - 服务提供方的支持和响应水平",
    "perceived quality": "感知质量 - 用户对产品或服务整体水平的主观评价",
    
    # Usage & Behavior
    "usage": "使用 - 用户实际使用信息系统的频率或程度",
    "behavioral intention": "行为意向 - 用户打算使用某技术的主观意愿",
    "continuance intention": "持续使用意向 - 用户继续使用某系统的意愿",
    "continuance": "持续使用 - 用户长期坚持使用某系统",
    
    # Engagement & Experience
    "engagement": "参与/投入 - 用户在系统中的活跃程度和情感卷入",
    "flow": "心流 - 用户完全沉浸于某活动的最佳体验状态",
    "flow experience": "心流体验 - 用户进入高度专注和愉悦的状态",
    "social presence": "社会临场感 - 在虚拟环境中感受到他人存在的程度",
    "perceived enjoyment": "感知愉悦 - 使用系统过程中感受到的乐趣",
    "perceived interactivity": "感知交互性 - 用户感受到与系统互动的即时性和双向性",
    "perceived personalization": "感知个性化 - 用户感受到系统为自己量身定制的程度",
    "perceived authenticity": "感知真实性 - 用户认为信息或服务真实可靠的程度",
    
    # Self-efficacy & Control
    "self-efficacy": "自我效能感 - 个人对自己完成某项任务能力的信心",
    "computer self-efficacy": "计算机自我效能感 - 对自己使用计算机能力的信心",
    "perceived behavioral control": "感知行为控制 - 个人认为执行某行为的难易程度",
    "perceived usefulness": "感知有用性 - 用户认为使用某系统能提高工作绩效的程度",
    "perceived ease of use": "感知易用性 - 用户认为使用某系统的容易程度",
    "perceived value": "感知价值 - 用户对付出与回报之间关系的判断",
    "perceived credibility": "感知可信度 - 用户对信息来源可靠性的判断",
    
    # Social & Influence
    "social influence": "社会影响 - 重要他人对个人使用某技术的影响程度",
    "subjective norm": "主观规范 - 个人感知到的社会压力",
    "social exchange": "社会交换 - 人与人之间基于互惠的资源交换",
    "knowledge sharing": "知识共享 - 个人向他人传递和分享知识的行为",
    "user generated content": "用户生成内容 - 用户创建并分享的各类内容",
    "electronic word of mouth": "电子口碑 - 用户在网络上对产品或服务的评价",
    
    # Organizational
    "organizational support": "组织支持 - 组织为员工提供的资源和帮助",
    "top management support": "高层管理支持 - 组织领导对某项目的重视和资源投入",
    "perceived organizational support": "感知组织支持 - 员工感受到组织关心自己贡献和福利的程度",
    
    # Competitive & Strategic
    "competitive advantage": "竞争优势 - 企业相对于竞争对手的优势地位",
    "firm performance": "企业绩效 - 组织在财务、运营等方面的整体表现",
    "resources": "资源 - 组织拥有的各类资产、能力和知识",
    "capabilities": "能力 - 组织整合和运用资源以完成任务的技能",
    
    # Gratifications
    "gratifications sought": "寻求满足 - 用户带着特定需求去使用媒体",
    "gratifications obtained": "获得满足 - 用户实际从媒体使用中获得的满足",
    "media use": "媒体使用 - 用户接触和使用各种媒体的行为",
    
    # Trust components
    "benevolence": "善意 - 相信对方会关心自己的利益",
    "integrity": "诚信 - 相信对方会遵守道德准则和承诺",
    "competence": "能力 - 相信对方具备完成任务所需的技能",
    
    # Protection
    "perceived severity": "感知严重性 - 认为威胁发生后果的严重程度",
    "perceived vulnerability": "感知脆弱性 - 认为自己遭受威胁的可能性",
    "response efficacy": "应对效能 - 相信防护措施有效的程度",
    "protection motivation": "保护动机 - 采取防护行为的意愿",
    "threat appraisal": "威胁评估 - 对潜在威胁的感知和评价",
    "coping appraisal": "应对评估 - 对自己应对威胁能力的判断",
    
    # Justice
    "distributive justice": "分配公平 - 对结果分配是否公平的感知",
    "procedural justice": "程序公平 - 对决策过程是否公平的感知",
    "interactional justice": "交互公平 - 对人际对待是否公平的感知",
    
    # Media
    "media richness": "媒介丰富度 - 媒介传递多种线索和即时反馈的能力",
    "challenge-skill balance": "挑战-技能平衡 - 任务难度与个人能力的匹配",
    "clear goals": "明确目标 - 活动有清晰的方向和期望",
    "immediate feedback": "即时反馈 - 行为结果能迅速得到回应",
    
    # ECM
    "expectation confirmation": "期望确认 - 实际体验达到或超过预期",
    
    # Platform
    "platform governance": "平台治理 - 平台对参与者行为的规则和管理",
    
    # Other
    "loyalty": "忠诚度 - 用户持续选择和推荐某品牌或系统的倾向",
    "attitude": "态度 - 个人对某对象的正面或负面评价倾向",
    "habit": "习惯 - 通过重复形成的自动化行为模式",
    "hedonic motivation": "享乐动机 - 追求乐趣和愉悦的内在驱动力",
    "price value": "价格价值 - 用户对付出成本与获得收益的权衡",
    "facilitating conditions": "便利条件 - 支持使用某技术的外部环境和资源",
    "effort expectancy": "努力期望 - 使用某系统所需付出努力的预期",
    "performance expectancy": "绩效期望 - 使用某系统能带来绩效提升的预期",
    "relative advantage": "相对优势 - 新技术相比现有方案的优越程度",
    "trialability": "可试用性 - 能够在承诺前先尝试新技术的程度",
    "observability": "可观察性 - 使用新技术的结果能被他人看到的程度",
    "asset specificity": "资产专用性 - 为特定交易投入的不可转移资产",
    "uncertainty": "不确定性 - 环境或交易中不可预测因素的程度",
    "information asymmetry": "信息不对称 - 交易双方掌握信息不均等的状态",
    "signal quality": "信号质量 - 发出信号传递真实信息的可靠程度",
    "signal credibility": "信号可信度 - 接收方对信号真实性的判断",
    "argument quality": "论证质量 - 说服性信息的逻辑性和说服力",
    "source credibility": "来源可信度 - 信息来源的可靠性和权威性",
    "intrinsic load": "内在负荷 - 学习材料本身的复杂度造成的认知负担",
    "extraneous load": "外在负荷 - 不良教学设计增加的额外认知负担",
    "germane load": "生成性负荷 - 用于理解和建构知识的认知投入",
    "emotional state": "情绪状态 - 用户在使用系统时的情感反应",
    "cognitive state": "认知状态 - 用户的思维活跃度和信息处理状态",
    "stimulus": "刺激 - 影响用户行为和决策的外部因素",
    "organism": "有机体/内部反应 - 用户对刺激的内在认知和情感反应",
    "response": "响应 - 用户在认知和情感反应后的行为表现",
    "feedback immediacy": "反馈即时性 - 系统对用户操作的响应速度",
    "multiple cues": "多重线索 - 媒介同时传递视觉、听觉等多种信息",
    "language variety": "语言多样性 - 媒介支持的表达方式丰富程度",
    "intimacy": "亲密感 - 人际交往中的亲近和私密程度",
    "immediacy": "即时性 - 沟通的非延迟特性",
    "media choice": "媒介选择 - 用户选择特定沟通渠道的决策",
    "signal": "信号 - 传递信息或意图的可观察行为或特征",
    "coercive pressure": "强制压力 - 来自法律法规或权力机构的合规要求",
    "mimetic pressure": "模仿压力 - 模仿成功竞争对手行为的驱动力",
    "normative pressure": "规范压力 - 来自行业标准或专业规范的压力",
    "institutional isomorphism": "制度同构 - 组织在制度压力下趋于相似化",
    "adverse selection": "逆向选择 - 信息不对称导致的低质量选择",
    "moral hazard": "道德风险 - 签约后因信息不对称产生的投机行为",
    "incentive alignment": "激励对齐 - 通过机制设计使各方利益一致",
    "monitoring": "监控 - 对行为和绩效的持续观察和评估",
    "reciprocity": "互惠 - 以善意回报善意的社会规范",
    "perceived benefits": "感知收益 - 用户认为获得的好处和价值",
    "perceived costs": "感知成本 - 用户认为需要付出的代价",
    "commitment": "承诺 - 对关系或组织的持续投入和忠诚",
    "risk": "风险 - 某行为可能带来负面结果的不确定性",
    "intention": "意向 - 采取特定行为的计划和决心",
    "attitude toward use": "使用态度 - 对使用某技术的正面或负面评价",
    "actual use": "实际使用 - 用户真正使用系统的行为",
    "use/intention to use": "使用/使用意向 - 实际使用行为或使用意愿",
    "net benefits": "净收益 - 使用系统带来的整体正面效果",
    "trustworthiness": "可信度 - 值得信赖的整体程度",
    "argument quality": "论证质量 - 信息本身的说服力",
    "central route": "中心路径 - 通过深入思考和分析形成态度",
    "peripheral route": "边缘路径 - 通过表面线索快速形成态度",
    "elaboration likelihood": "精细加工可能性 - 个体深入处理信息的动机和能力",
    "attitude change": "态度改变 - 对某对象评价的转变",
}

# Also add Chinese explanations for theories
THEORY_ZH = {
    "Technology Acceptance Model (TAM)": "技术接受模型 - 解释用户为何接受或拒绝信息技术的经典理论",
    "UTAUT/UTAUT2": "统一技术接受与使用理论 - 整合八种理论的综合模型",
    "Task-Technology Fit (TTF)": "任务技术匹配理论 - 强调技术功能必须匹配任务需求",
    "Expectation-Confirmation Model (ECM)": "期望确认模型 - 解释用户持续使用意愿的理论",
    "DeLone & McLean IS Success": "DeLone & McLean信息系统成功模型 - 评估IS成功的综合框架",
    "Social Cognitive Theory (SCT)": "社会认知理论 - 强调个人、行为、环境三元交互",
    "Theory of Planned Behavior (TPB)": "计划行为理论 - 态度、主观规范和感知控制决定行为意向",
    "Diffusion of Innovation (DOI)": "创新扩散理论 - 解释新思想和技术如何在社会中传播",
    "Protection Motivation Theory (PMT)": "保护动机理论 - 威胁评估和应对评估驱动保护行为",
    "Uses and Gratifications": "使用与满足理论 - 用户主动选择媒体以满足特定需求",
    "Social Exchange Theory": "社会交换理论 - 人际关系基于成本-收益的理性交换",
    "Institutional Theory": "制度理论 - 组织行为受合法性追求和制度压力影响",
    "Resource-Based View (RBV)": "资源基础观 - 企业独特资源决定竞争优势",
    "Transaction Cost Theory": "交易成本理论 - 经济交易的成本决定组织边界和治理",
    "Agency Theory": "代理理论 - 委托人与代理人之间的利益冲突与协调",
    "Signaling Theory": "信号理论 - 信息优势方通过信号向劣势方传递质量信息",
    "Elaboration Likelihood Model (ELM)": "精细加工可能性模型 - 中心路径和边缘路径的说服机制",
    "Cognitive Load Theory": "认知负荷理论 - 学习效果受工作记忆容量限制",
    "Flow Theory": "心流理论 - 完全沉浸活动时的最佳体验状态",
    "Trust Theory": "信任理论 - 信任由能力、善意、诚信三维度构成",
    "Stimulus-Organism-Response (S-O-R)": "刺激-有机体-反应模型 - 外部刺激通过内部状态引发行为",
    "Media Richness Theory": "媒介丰富度理论 - 不同媒介传递信息的能力不同",
    "Social Presence Theory": "社会临场感理论 - 媒介使用户感受他人存在的程度",
    "Media Naturalness Theory": "媒介自然性理论 - 越接近面对面交流的媒介越有效",
    "Computer-Mediated Communication": "计算机中介传播 - 通过计算机技术进行的人际沟通",
    "Normalization Process Theory": "常态化过程理论 - 解释新实践如何被整合到日常工作中",
    "Technology Threat Avoidance": "技术威胁回避理论 - 威胁感知和应对能力影响回避行为",
    "Value-Based Adoption Model": "价值采纳模型 - 感知价值决定技术采纳决策",
    "Cognitive Dissonance Theory": "认知失调理论 - 不一致的认知引发不适，促进行为调整",
    "Psychological Contract": "心理契约 - 雇佣关系中的隐性期望和承诺",
    "Justice Theory": "公平理论 - 人们对分配、程序和交互公平的感知影响态度行为",
}

# Update data
for var_name, desc in VARIABLE_ZH.items():
    if var_name in data['variables']:
        data['variables'][var_name]['zh_description'] = desc

for theory_name, desc in THEORY_ZH.items():
    if theory_name in data['theories']:
        data['theories'][theory_name]['zh_description'] = desc

# Save updated data
with open('theory_relationship_db.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f'Updated {len(VARIABLE_ZH)} variable descriptions')
print(f'Updated {len(THEORY_ZH)} theory descriptions')
print('Saved to theory_relationship_db.json')
