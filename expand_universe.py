#!/usr/bin/env python3
import json

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json', 'r', encoding='utf-8') as f:
    VDB = json.load(f)

NEW_VARS = {
    'SNS Fatigue': {
        'name_en': 'SNS Fatigue', 'name_zh': '社交媒体疲劳',
        'definition': 'Subjective feeling of being fed up with social networking site use (Ravindran et al., 2014)',
        'definition_zh': '对使用社交媒体感到厌倦的主观感受',
        'dimensions': ['Feature Fatigue', 'Information Fatigue', 'Social Fatigue', 'Communication Fatigue'],
        'scales': [{'name': 'Ravindran et al. (2014)', 'items': 16, 'source': 'TM'}, {'name': 'Yin et al. (2018)', 'items': 4, 'source': 'CHB'}],
        'antecedents': ['Overload', 'Privacy Concerns', 'Social Comparison', 'Compulsive Use', 'Notifications'],
        'consequences': ['Discontinuance', 'Reduced Engagement', 'Switching', 'Negative WOM', 'Detachment'],
        'mediators': ['Emotional Exhaustion', 'Dissatisfaction'],
        'moderators': ['Age', 'Gender', 'Platform Type', 'Addiction Level'],
        'key_refs': ['Ravindran et al. 2014 TM', 'Yin et al. 2018 CHB', 'Luqman et al. 2017 CHB'],
        'trend': 'rising_fast'
    },
    'Discontinuance': {
        'name_en': 'Discontinuance Intention', 'name_zh': '中断使用意向',
        'definition': 'Intention to stop or reduce use of a technology (Cao & Sun, 2018)',
        'definition_zh': '停止或减少使用某技术的意向',
        'dimensions': ['Temporary Quitting', 'Permanent Abandonment', 'Reduced Use'],
        'scales': [{'name': 'Cao & Sun (2018)', 'items': 4, 'source': 'I&amp;M'}, {'name': 'Maier et al. (2015)', 'items': 3, 'source': 'AMCIS'}],
        'antecedents': ['SNS Fatigue', 'Dissatisfaction', 'Privacy Concerns', 'Social Comparison', 'Overload', 'Stress'],
        'consequences': ['Actual Quitting', 'Platform Migration', 'Usage Reduction'],
        'mediators': ['Fatigue', 'Burnout', 'Regret'],
        'moderators': ['Addiction', 'Switching Costs', 'Alternative Availability'],
        'key_refs': ['Cao & Sun 2018 I&amp;M', 'Maier et al. 2015 AMCIS', 'Ravindran et al. 2014 TM'],
        'trend': 'rising_fast'
    },
    'Personalization': {
        'name_en': 'Personalization', 'name_zh': '个性化',
        'definition': 'Tailoring services and products to individual user characteristics (Tam & Ho, 2006)',
        'definition_zh': '根据用户个人特征定制服务和产品',
        'dimensions': ['Content Personalization', 'Interface Personalization', 'Recommendation Personalization'],
        'scales': [{'name': 'Tam & Ho (2006)', 'items': 3, 'source': 'MISQ'}, {'name': 'Li & Unger (2012)', 'items': 4, 'source': 'DSS'}],
        'antecedents': ['User Data Collection', 'AI/ML Capability', 'Profile Completeness'],
        'consequences': ['Satisfaction', 'Engagement', 'Purchase Intention', 'Privacy Concerns', 'Creepiness'],
        'mediators': ['Perceived Value', 'Relevance', 'Trust'],
        'moderators': ['Privacy Concerns', 'Transparency', 'User Control', 'Privacy Calculus'],
        'key_refs': ['Tam & Ho 2006 MISQ', 'Li & Unger 2012 DSS', 'Aguirre et al. 2015 JM'],
        'trend': 'rising_fast'
    },
    'Algorithm Aversion': {
        'name_en': 'Algorithm Aversion', 'name_zh': '算法厌恶',
        'definition': 'Tendency to discount algorithmic advice relative to identical human advice (Dietvorst et al., 2015)',
        'definition_zh': '相对于同等人类建议，更不信任算法建议的倾向',
        'dimensions': ['General Aversion', 'Advice Discounting', 'Avoidance'],
        'scales': [{'name': 'Dietvorst et al. (2015)', 'items': 'experimental', 'source': 'JEPG'}, {'name': 'Logg et al. (2019)', 'items': 'experimental', 'source': 'OBHDP'}],
        'antecedents': ['Algorithm Errors Observed', 'Lack of Understanding', 'Loss of Control', 'Unfairness Perception'],
        'consequences': ['Resistance to AI', 'Reduced AI Use', 'Preference for Human', 'Distrust'],
        'mediators': ['Perceived Fairness', 'Trust', 'Understanding'],
        'moderators': ['Task Type', 'Error Visibility', 'Explanation Availability', 'Autonomy'],
        'key_refs': ['Dietvorst et al. 2015 JEPG', 'Logg et al. 2019 OBHDP', 'Mahmud et al. 2022 JBR'],
        'trend': 'rising_fast'
    },
    'IT Identity': {
        'name_en': 'IT Identity', 'name_zh': 'IT身份认同',
        'definition': 'Extent to which an individual views IT use as integral to their sense of self (Carter & Grover, 2015)',
        'definition_zh': '个人将IT使用视为自我认同不可或缺部分的程度',
        'dimensions': ['IT Dependence', 'IT Emotional Energy', 'IT Relatedness'],
        'scales': [{'name': 'Carter & Grover (2015)', 'items': 12, 'source': 'MISQ'}],
        'antecedents': ['IT Use Breadth', 'IT Use Depth', 'Self-Concept Fit', 'Social Influence'],
        'consequences': ['IT Use Behavior', 'Adaptation', 'Innovation', 'Continuance', 'Non-Use Anxiety'],
        'mediators': [],
        'moderators': ['Technology Type', 'Voluntariness'],
        'key_refs': ['Carter & Grover 2015 MISQ', 'Carter et al. 2020 ISR', 'Steinicke et al. 2022'],
        'trend': 'rising'
    },
    'IT Mindfulness': {
        'name_en': 'IT Mindfulness', 'name_zh': 'IT正念',
        'definition': 'IT-use specific mindfulness reflecting openness to novelty and alertness to context (Thatcher et al., 2018)',
        'definition_zh': 'IT使用中的正念，体现对新颖性的开放和对情境的警觉',
        'dimensions': ['IT Alertness', 'IT Openness', 'IT Focus'],
        'scales': [{'name': 'Thatcher et al. (2018)', 'items': 11, 'source': 'MISQ'}],
        'antecedents': ['Trait Mindfulness', 'Training', 'Encouragement'],
        'consequences': ['Better Performance', 'Less Technostress', 'Adaptive Use', 'Less Routine Errors'],
        'mediators': ['Cognitive Absorption'],
        'moderators': ['Task Complexity', 'Technology Maturity'],
        'key_refs': ['Thatcher et al. 2018 MISQ', 'Thatcher & Zimmer 2020 EJIS'],
        'trend': 'rising'
    },
    'IT Governance': {
        'name_en': 'IT Governance', 'name_zh': 'IT治理',
        'definition': 'Specifying decision rights and accountability framework to encourage desirable IT behavior (Weill & Ross, 2004)',
        'definition_zh': '明确决策权和问责框架以鼓励期望的IT行为',
        'dimensions': ['IT Decision Rights', 'IT Structures', 'IT Processes', 'IT Relational Mechanisms'],
        'scales': [{'name': 'Weill & Ross (2004)', 'items': 'framework', 'source': 'Book'}, {'name': 'De Haes & Van Grembergen (2009)', 'items': 15, 'source': 'ISJ'}],
        'antecedents': ['Firm Size', 'Industry', 'IT Strategic Importance', 'Top Management Support'],
        'consequences': ['IT Alignment', 'IT Value', 'IT Performance', 'Business-IT Alignment'],
        'mediators': ['IT Alignment'],
        'moderators': ['Firm Size', 'Industry', 'IT Intensity'],
        'key_refs': ['Weill & Ross 2004 Book', 'De Haes & Van Grembergen 2009 ISJ', 'Sambamurthy & Zmud 2000 ISR'],
        'trend': 'stable'
    },
    'Knowledge Sharing': {
        'name_en': 'Knowledge Sharing', 'name_zh': '知识共享',
        'definition': 'Act of making knowledge available to others (Hendriks, 1999)',
        'definition_zh': '使知识可供他人获取的行为',
        'dimensions': ['Explicit Sharing', 'Tacit Sharing', 'Community Participation'],
        'scales': [{'name': 'Bock et al. (2005)', 'items': 4, 'source': 'MISQ'}, {'name': 'Kankanhalli et al. (2005)', 'items': 4, 'source': 'ISR'}],
        'antecedents': ['Expected Reciprocity', 'Self-Efficacy', 'Enjoyment in Helping', 'Organizational Climate', 'Trust'],
        'consequences': ['Innovation', 'Performance', 'Team Effectiveness', 'Competitive Advantage'],
        'mediators': ['Motivation'],
        'moderators': ['IT Support', 'Organization Culture', 'Network Ties'],
        'key_refs': ['Bock et al. 2005 MISQ', 'Kankanhalli et al. 2005 ISR', 'Wasko & Faraj 2005 ISR'],
        'trend': 'declining'
    },
    'Digital Divide': {
        'name_en': 'Digital Divide', 'name_zh': '数字鸿沟',
        'definition': 'Gap between those with and without access to ICT (NTIA, 1999)',
        'definition_zh': '有无信息通信技术接入者之间的差距',
        'dimensions': ['Access Divide', 'Skills Divide', 'Usage Divide', 'Outcome Divide'],
        'scales': [{'name': 'Wei et al. (2011)', 'items': 'multi-level', 'source': 'JCMC'}],
        'antecedents': ['Income', 'Education', 'Age', 'Geography', 'Infrastructure'],
        'consequences': ['Information Access Gap', 'Employment Gap', 'Education Gap', 'Social Exclusion'],
        'mediators': ['Digital Literacy', 'Self-Efficacy'],
        'moderators': ['Government Policy', 'Infrastructure Investment', 'Education Programs'],
        'key_refs': ['NTIA 1999 Report', 'Wei et al. 2011 JCMC', 'Hargittai 2002 JCMC'],
        'trend': 'stable'
    },
    'IT Agility': {
        'name_en': 'IT Agility', 'name_zh': 'IT敏捷性',
        'definition': 'Ability of IT to respond to environmental changes (Sambamurthy et al., 2003)',
        'definition_zh': 'IT应对环境变化的能力',
        'dimensions': ['IT Infrastructure Flexibility', 'IT Personnel Skills', 'IT Development Process'],
        'scales': [{'name': 'Lu & Ramamurthy (2011)', 'items': 12, 'source': 'MISQ'}],
        'antecedents': ['IT Investment', 'IT Capability', 'Organizational Learning', 'Entrepreneurial Alertness'],
        'consequences': ['Firm Agility', 'Competitive Advantage', 'Performance', 'Innovation'],
        'mediators': ['Firm Agility'],
        'moderators': ['Environmental Dynamism', 'Industry'],
        'key_refs': ['Sambamurthy et al. 2003 MISQ', 'Lu & Ramamurthy 2011 MISQ', 'Overby et al. 2006 I&amp;M'],
        'trend': 'rising'
    },
    'IT-Business Alignment': {
        'name_en': 'IT-Business Alignment', 'name_zh': 'IT业务对齐',
        'definition': 'Degree of fit and integration between business and IT strategies (Henderson & Venkatraman, 1993)',
        'definition_zh': '业务战略与IT战略之间的契合与整合程度',
        'dimensions': ['Strategic Alignment', 'Operational Alignment', 'Cultural Alignment'],
        'scales': [{'name': 'Reich & Benbasat (2000)', 'items': 'qualitative', 'source': 'MISQ'}, {'name': 'Chan et al. (2006)', 'items': 8, 'source': 'ISR'}],
        'antecedents': ['Shared Domain Knowledge', 'IT Implementation Success', 'Communication', 'CEO-CIO Interaction'],
        'consequences': ['IT Value', 'Business Performance', 'Innovation', 'IS Effectiveness'],
        'mediators': [],
        'moderators': ['Environmental Uncertainty', 'Firm Size', 'Industry'],
        'key_refs': ['Henderson & Venkatraman 1993 SMR', 'Reich & Benbasat 2000 MISQ', 'Chan et al. 2006 ISR'],
        'trend': 'stable'
    },
}

VDB['variables'].update(NEW_VARS)
VDB['metadata']['total_variables'] = len(VDB['variables'])

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json', 'w', encoding='utf-8') as f:
    json.dump(VDB, f, ensure_ascii=False, indent=2)

print(f'Total: {len(VDB["variables"])} variables')
print('All:', list(VDB['variables'].keys()))
