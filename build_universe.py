#!/usr/bin/env python3
import json

VDB = {
    'metadata': {'name': 'Variable Universe', 'version': '1.0'},
    'variables': {
        'Trust': {
            'name_en': 'Trust', 'name_zh': '信任',
            'definition': 'Psychological state of accepting vulnerability based on positive expectations (Rousseau et al., 1998)',
            'definition_zh': '基于对他人意图的积极预期而接受脆弱性的心理状态',
            'dimensions': ['Ability', 'Benevolence', 'Integrity'],
            'scales': [
                {'name': 'McKnight et al. (2002)', 'items': 16, 'source': 'ISR'},
                {'name': 'Gefen (2000)', 'items': 5, 'source': 'Omega'},
            ],
            'antecedents': ['Website Quality', 'SLC', 'Past Experience', 'Disposition to Trust', 'Information Quality', 'Social Presence'],
            'consequences': ['Purchase Intention', 'Adoption', 'Loyalty', 'Satisfaction', 'Reduced Risk', 'Info Disclosure'],
            'mediators': ['Perceived Risk', 'Attitude', 'Satisfaction'],
            'moderators': ['Risk Propensity', 'Culture', 'Product Type', 'Experience'],
            'key_refs': ['McKnight et al. 2002 ISR', 'Gefen 2000 Omega', 'Jarvenpaa et al. 2000', 'Mayer et al. 1995 AMR'],
            'trend': 'rising'
        },
        'Satisfaction': {
            'name_en': 'Satisfaction', 'name_zh': '满意度',
            'definition': 'Summary psychological state from disconfirmed expectations (Oliver, 1980)',
            'definition_zh': '期望被否定后的概括性心理状态',
            'dimensions': ['Overall', 'Transaction-Specific', 'Cumulative'],
            'scales': [
                {'name': 'Bhattacherjee (2001)', 'items': 3, 'source': 'MISQ'},
                {'name': 'DeLone & McLean (2003)', 'items': 4, 'source': 'ISR'},
            ],
            'antecedents': ['Confirmation', 'PU', 'Info Quality', 'System Quality', 'Service Quality', 'Trust', 'Value'],
            'consequences': ['Continuance', 'Loyalty', 'WOM', 'Repurchase', 'Net Benefits'],
            'mediators': ['Trust', 'Perceived Value'],
            'moderators': ['Gender', 'Experience', 'Switching Costs'],
            'key_refs': ['Bhattacherjee 2001 MISQ', 'Oliver 1980 JMR', 'DeLone & McLean 2003 ISR'],
            'trend': 'stable'
        },
        'Engagement': {
            'name_en': 'Engagement', 'name_zh': '用户参与',
            'definition': 'Quality of user experience with challenge, affect, attention, interactivity (OBrien & Toms, 2008)',
            'definition_zh': '以挑战、情感、注意力、交互性为特征的用户体验质量',
            'dimensions': ['Cognitive', 'Emotional', 'Behavioral', 'Social'],
            'scales': [
                {'name': 'OBrien & Toms (2008)', 'items': 31, 'source': 'HCI'},
                {'name': 'Vivek et al. (2012)', 'items': 10, 'source': 'JM'},
            ],
            'antecedents': ['Enjoyment', 'Flow', 'Interactivity', 'Content Quality', 'Gamification', 'Personalization'],
            'consequences': ['Loyalty', 'Continuance', 'Co-creation', 'WOM', 'Purchase Intention'],
            'mediators': ['Flow', 'Brand Attachment'],
            'moderators': ['Platform Type', 'Motivation', 'Culture'],
            'key_refs': ['OBrien & Toms 2008 JASIST', 'Brodie et al. 2013 JBR', 'Vivek et al. 2012 JM'],
            'trend': 'rising_fast'
        },
        'Adoption': {
            'name_en': 'Adoption', 'name_zh': '技术采纳',
            'definition': 'Decision to make full use of innovation as best course of action (Rogers, 2003)',
            'definition_zh': '决定充分利用某项创新作为最佳行动方案',
            'dimensions': ['Initial', 'Post-Adoption', 'Continued', 'Forced'],
            'scales': [
                {'name': 'Davis (1989) TAM', 'items': 2, 'source': 'MISQ'},
                {'name': 'Venkatesh et al. (2003) UTAUT', 'items': 8, 'source': 'MISQ'},
            ],
            'antecedents': ['PU', 'PEOU', 'Social Influence', 'FC', 'Trust', 'Relative Advantage', 'Compatibility', 'Risk', 'Image', 'Trialability'],
            'consequences': ['Actual Use', 'Performance', 'Satisfaction', 'Continuance'],
            'mediators': ['Attitude', 'Behavioral Intention'],
            'moderators': ['Gender', 'Age', 'Experience', 'Voluntariness'],
            'key_refs': ['Davis 1989 MISQ', 'Venkatesh et al. 2003 MISQ', 'Rogers 2003 Book', 'Moore & Benbasat 1991 ISR'],
            'trend': 'stable'
        },
        'Resistance': {
            'name_en': 'Resistance', 'name_zh': '技术抵制',
            'definition': 'Opposition behavior toward IS implementation (Lapointe & Rivard, 2005)',
            'definition_zh': '对信息系统实施的反对行为',
            'dimensions': ['Passive', 'Active', 'Aggressive', 'Avoidance'],
            'scales': [
                {'name': 'Lapointe & Rivard (2005)', 'items': 0, 'source': 'MISQ'},
                {'name': 'Kim & Kankanhalli (2009)', 'items': 6, 'source': 'MISQ'},
            ],
            'antecedents': ['Switching Costs', 'Status Quo Bias', 'Perceived Threat', 'Loss of Autonomy', 'Job Insecurity', 'Change Fatigue'],
            'consequences': ['Non-Compliance', 'Workarounds', 'System Failure', 'Reduced Performance'],
            'mediators': ['Perceived Threat', 'Cognitive Dissonance'],
            'moderators': ['User Participation', 'Mgmt Support', 'IS Maturity'],
            'key_refs': ['Lapointe & Rivard 2005 MISQ', 'Kim & Kankanhalli 2009 MISQ', 'Markus 1983 CACM'],
            'trend': 'rising'
        },
        'Overload': {
            'name_en': 'Information Overload', 'name_zh': '信息过载',
            'definition': 'When info exceeds processing capacity, degrading decisions (Eppler & Mengis, 2004)',
            'definition_zh': '信息量超出处理能力，导致决策质量下降',
            'dimensions': ['Info Overload', 'Comm Overload', 'Feature Overload', 'Social Overload'],
            'scales': [
                {'name': 'Karr-Wisniewski & Lu (2010)', 'items': 18, 'source': 'ISM'},
                {'name': 'Lee et al. (2016)', 'items': 4, 'source': 'ISR'},
            ],
            'antecedents': ['Info Quantity', 'Info Velocity', 'Network Size', 'Notifications', 'Platform Features'],
            'consequences': ['Satisfaction Decline', 'Fatigue', 'Discontinuance', 'Stress', 'Reduced Performance'],
            'mediators': ['Cognitive Load', 'Technostress', 'SNS Fatigue'],
            'moderators': ['Expertise', 'Need for Cognition', 'Coping Strategies'],
            'key_refs': ['Eppler & Mengis 2004 DSJ', 'Karr-Wisniewski & Lu 2010 ISM', 'Lee et al. 2016 ISR'],
            'trend': 'rising_fast'
        },
        'Perceived Usefulness': {
            'name_en': 'Perceived Usefulness', 'name_zh': '感知有用性',
            'definition': 'Degree to which using a system enhances job performance (Davis, 1989)',
            'definition_zh': '使用某系统能提高工作绩效的程度',
            'dimensions': ['Unidimensional'],
            'scales': [{'name': 'Davis (1989)', 'items': 6, 'source': 'MISQ'}, {'name': 'Venkatesh & Davis (2000)', 'items': 4, 'source': 'MS'}],
            'antecedents': ['Image', 'Result Demonstrability', 'Output Quality', 'Voluntariness', 'Social Influence'],
            'consequences': ['Attitude', 'Behavioral Intention', 'Actual Use', 'Satisfaction'],
            'mediators': ['Attitude'],
            'moderators': ['Experience', 'Voluntariness', 'Gender'],
            'key_refs': ['Davis 1989 MISQ', 'Venkatesh & Davis 2000 MS'],
            'trend': 'stable'
        },
        'Perceived Ease of Use': {
            'name_en': 'Perceived Ease of Use', 'name_zh': '感知易用性',
            'definition': 'Degree to which using a system is free of effort (Davis, 1989)',
            'definition_zh': '使用某系统所需付出努力的程度',
            'dimensions': ['Unidimensional'],
            'scales': [{'name': 'Davis (1989)', 'items': 6, 'source': 'MISQ'}],
            'antecedents': ['Computer Self-Efficacy', 'External Control', 'Computer Anxiety', 'Usability'],
            'consequences': ['PU', 'Attitude', 'BI', 'Actual Use', 'Enjoyment'],
            'mediators': ['PU', 'Attitude'],
            'moderators': ['Gender', 'Age', 'Experience'],
            'key_refs': ['Davis 1989 MISQ', 'Venkatesh et al. 2003 MISQ'],
            'trend': 'stable'
        },
        'Flow': {
            'name_en': 'Flow', 'name_zh': '心流',
            'definition': 'Holistic sensation of total immersion in an activity (Csikszentmihalyi, 1990)',
            'definition_zh': '完全沉浸于某活动的整体感受',
            'dimensions': ['Challenge-Skill Balance', 'Clear Goals', 'Immediate Feedback', 'Concentration', 'Control', 'Telepresence'],
            'scales': [
                {'name': 'Webster et al. (1993)', 'items': 12, 'source': 'HCI'},
                {'name': 'Koufaris (2002)', 'items': 6, 'source': 'ISR'},
            ],
            'antecedents': ['Challenge-Skill Balance', 'Clear Goals', 'Feedback', 'Interactivity', 'Telepresence'],
            'consequences': ['Enjoyment', 'Exploration', 'Engagement', 'Impulse Buying', 'Continuance'],
            'mediators': [],
            'moderators': ['Task Type', 'User Skill', 'Technology Type'],
            'key_refs': ['Csikszentmihalyi 1990 Book', 'Koufaris 2002 ISR', 'Guo & Poole 2009 ISJ'],
            'trend': 'stable'
        },
        'Social Presence': {
            'name_en': 'Social Presence', 'name_zh': '社会临场感',
            'definition': 'Degree of salience of the other person in the interaction (Short et al., 1976)',
            'definition_zh': '交互中对他人存在感的显著程度',
            'dimensions': ['Awareness', 'Social Attraction', 'Social Presence'],
            'scales': [
                {'name': 'Kumar & Benbasat (2006)', 'items': 5, 'source': 'MISQ'},
                {'name': 'Gefen & Straub (2004)', 'items': 3, 'source': 'DSN'},
            ],
            'antecedents': ['Media Richness', 'Interactivity', 'Human Touch', 'Social Features'],
            'consequences': ['Trust', 'Enjoyment', 'Satisfaction', 'Purchase Intention', 'Social Commerce'],
            'mediators': ['Trust'],
            'moderators': ['Task Type', 'Culture', 'Product Type'],
            'key_refs': ['Short et al. 1976 Book', 'Gefen & Straub 2004 DSN', 'Hassanein & Head 2007 IJEC'],
            'trend': 'rising'
        },
        'Technostress': {
            'name_en': 'Technostress', 'name_zh': '技术压力',
            'definition': 'Stress experienced by end users of ICTs (Tarafdar et al., 2007)',
            'definition_zh': '终端用户使用信息通信技术时感受到的压力',
            'dimensions': ['Techno-overload', 'Techno-invasion', 'Techno-complexity', 'Techno-insecurity', 'Techno-uncertainty'],
            'scales': [
                {'name': 'Tarafdar et al. (2007)', 'items': 23, 'source': 'DS'},
                {'name': 'Ragu-Nathan et al. (2008)', 'items': 10, 'source': 'ISR'},
            ],
            'antecedents': ['ICT Use Intensity', 'Intrusiveness', 'Complexity', 'Unreliability', 'Insecurity'],
            'consequences': ['Reduced Productivity', 'Job Dissatisfaction', 'Turnover Intention', 'Burnout', 'Resistance'],
            'mediators': [],
            'moderators': ['IT Self-Efficacy', 'Involvement', 'Organization Support'],
            'key_refs': ['Tarafdar et al. 2007 DS', 'Ragu-Nathan et al. 2008 ISR', 'Ayyagari et al. 2011 DS'],
            'trend': 'rising_fast'
        },
        'Perceived Risk': {
            'name_en': 'Perceived Risk', 'name_zh': '感知风险',
            'definition': 'Subjective expectation of a loss (Bauer, 1960; Featherman & Pavlou, 2003)',
            'definition_zh': '对损失的主观预期',
            'dimensions': ['Financial', 'Performance', 'Privacy', 'Security', 'Time', 'Psychological'],
            'scales': [
                {'name': 'Featherman & Pavlou (2003)', 'items': 25, 'source': 'IJECS'},
                {'name': 'Pavlou (2003)', 'items': 5, 'source': 'IJEC'},
            ],
            'antecedents': ['Uncertainty', 'Transaction Size', 'Vendor Reputation', 'Privacy Concerns'],
            'consequences': ['Adoption (neg)', 'Trust (neg)', 'Purchase Intention (neg)', 'Willingness to Transact (neg)'],
            'mediators': ['Attitude'],
            'moderators': ['Gender', 'Prior Experience', 'Product Category'],
            'key_refs': ['Featherman & Pavlou 2003 IJECS', 'Pavlou 2003 IJEC', 'Kim et al. 2008'],
            'trend': 'stable'
        },
        'Self-Efficacy': {
            'name_en': 'Self-Efficacy', 'name_zh': '自我效能',
            'definition': 'Belief in ones capability to organize and execute courses of action (Bandura, 1977)',
            'definition_zh': '对自己组织和执行行动能力的信念',
            'dimensions': ['General', 'Computer', 'Internet', 'Security', 'Mobile'],
            'scales': [
                {'name': 'Compeau & Higgins (1995)', 'items': 10, 'source': 'MS'},
                {'name': 'Bandura (2006)', 'items': 'varies', 'source': 'Book'},
            ],
            'antecedents': ['Past Experience', 'Verbal Persuasion', 'Vicarious Experience', 'Emotional State'],
            'consequences': ['Adoption', 'Performance', 'Usage', 'Perceived Ease of Use', 'Protection Behavior'],
            'mediators': [],
            'moderators': ['Task Complexity', 'Technology Type'],
            'key_refs': ['Bandura 1977 PR', 'Compeau & Higgins 1995 MS', 'Marakas et al. 1998 DS'],
            'trend': 'stable'
        },
        'Privacy Concern': {
            'name_en': 'Privacy Concern', 'name_zh': '隐私关注',
            'definition': 'Concern about organizational information privacy practices (Smith et al., 1996)',
            'definition_zh': '对组织信息隐私实践的担忧',
            'dimensions': ['Collection', 'Unauthorized Access', 'Errors', 'Secondary Use', 'Improper Access'],
            'scales': [
                {'name': 'CFIP (Smith et al., 1996)', 'items': 15, 'source': 'ISR'},
                {'name': 'IUIPC (Malhotra et al., 2004)', 'items': 10, 'source': 'ISR'},
            ],
            'antecedents': ['Past Experience', 'Privacy Awareness', 'Trust', 'Personality', 'Culture'],
            'consequences': ['Disclosure Intention (neg)', 'Adoption (neg)', 'Trust (neg)', 'Resistance'],
            'mediators': ['Trust', 'Perceived Risk'],
            'moderators': ['Gender', 'Age', 'Regulatory Environment', 'Benefits'],
            'key_refs': ['Smith et al. 1996 ISR', 'Malhotra et al. 2004 ISR', 'Xu et al. 2012 DSN'],
            'trend': 'rising_fast'
        },
        'Enjoyment': {
            'name_en': 'Perceived Enjoyment', 'name_zh': '感知愉悦',
            'definition': 'Extent to which using a system is perceived to be enjoyable (Davis et al., 1992)',
            'definition_zh': '使用某系统时感受到的乐趣程度',
            'dimensions': ['Unidimensional'],
            'scales': [
                {'name': 'Davis et al. (1992)', 'items': 4, 'source': 'IJMMS'},
            ],
            'antecedents': ['Ease of Use', 'Flow', 'Aesthetics', 'Interactivity', 'Novelty'],
            'consequences': ['Attitude', 'BI', 'Usage', 'Engagement', 'Continuance'],
            'mediators': ['Attitude'],
            'moderators': ['Technology Type', 'Gender'],
            'key_refs': ['Davis et al. 1992 IJMMS', 'van der Heijden 2004 ISR'],
            'trend': 'stable'
        },
        'Habit': {
            'name_en': 'Habit', 'name_zh': '习惯',
            'definition': 'Extent to which behavior is automatic (Limayem et al., 2007)',
            'definition_zh': '行为自动化的程度',
            'dimensions': ['Frequency', 'Recency', 'Automaticity'],
            'scales': [
                {'name': 'Limayem et al. (2007)', 'items': 4, 'source': 'MISQ'},
                {'name': 'Kim & Malhotra (2005)', 'items': 3, 'source': 'DSS'},
            ],
            'antecedents': ['Past Behavior Frequency', 'Satisfaction', 'Stable Context', 'Facilitating Conditions'],
            'consequences': ['Continued Use', 'Loyalty', 'Reduced Deliberation', 'Resistance to Change'],
            'mediators': [],
            'moderators': ['Intention', 'Disruption', 'Ambient Stimuli'],
            'key_refs': ['Limayem et al. 2007 MISQ', 'Kim & Malhotra 2005 DSS', 'Ortiz de Guinea & Markus 2009 MISQ'],
            'trend': 'rising'
        },
    }
}

with open(r'C:\Users\Administrator\.openclaw\workspace\is-theory-db\variable_universe.json', 'w', encoding='utf-8') as f:
    json.dump(VDB, f, ensure_ascii=False, indent=2)

print(f'Done! {len(VDB["variables"])} variables saved')
