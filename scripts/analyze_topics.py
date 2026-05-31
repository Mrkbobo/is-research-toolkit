#!/usr/bin/env python3
"""Analyze collected papers - generate topic map"""
import json

THEORY_KEYWORDS = {
    "TAM": ["technology acceptance model", "tam"],
    "UTAUT": ["utaut", "unified theory of acceptance"],
    "TTF": ["task-technology fit", "ttf"],
    "ECM": ["expectation-confirmation", "ecm", "post-acceptance"],
    "D&M IS Success": ["is success model", "delone", "mclean"],
    "SCT": ["social cognitive theory", "self-efficacy"],
    "TPB": ["theory of planned behavior", "tpb"],
    "DOI": ["diffusion of innovation", "diffusion theory"],
    "PMT": ["protection motivation", "pmt"],
    "U&G": ["uses and gratifications"],
    "SET": ["social exchange theory", "social exchange"],
    "Institutional": ["institutional theory", "institutional pressure"],
    "RBV": ["resource-based view", "rbv"],
    "TCE": ["transaction cost", "transaction cost economics"],
    "Agency": ["agency theory", "principal-agent"],
    "Signaling": ["signaling theory"],
    "ELM": ["elaboration likelihood", "elm"],
    "CLT": ["cognitive load"],
    "Flow": ["flow theory", "flow experience"],
    "Trust": ["trust theory", "trusting beliefs"],
    "S-O-R": ["stimulus-organism-response", "sor model"],
    "Media Richness": ["media richness"],
    "Social Presence": ["social presence"],
    "Justice": ["justice theory", "distributive justice", "procedural justice"],
}

METHOD_KEYWORDS = {
    "Survey/SEM": ["survey", "questionnaire", "self-report", "likert scale", "structural equation", "sem", "pls", "partial least"],
    "Experiment": ["experiment", "experimental", "treatment", "control group", "randomized", "between-subjects", "within-subjects"],
    "Archival Data": ["archival data", "secondary data", "panel data", "longitudinal data", "financial data", "stock", "market data"],
    "Case/Interview": ["case study", "case research", "interview", "grounded theory"],
    "Text Mining/ML": ["text mining", "natural language processing", "nlp", "sentiment analysis", "topic modeling", "machine learning", "deep learning"],
    "Simulation": ["simulation", "agent-based", "system dynamics"],
    "Meta-Analysis": ["meta-analysis", "meta analysis"],
    "Content Analysis": ["content analysis", "coding scheme"],
    "Econometrics": ["econometric", "difference-in-differences", "regression discontinuity", "instrumental variable", "propensity score"],
    "Design Science": ["design science", "artifact", "design research"],
}

SAMPLE_KEYWORDS = {
    "Online Users": ["online users", "online consumers", "internet users", "web users", "social media users"],
    "Students": ["students", "undergraduate", "graduate students", "university"],
    "IT Professionals": ["it professionals", "software developers", "programmers", "it staff"],
    "Managers/Executives": ["managers", "executives", "senior management", "ceo", "cio"],
    "Healthcare": ["healthcare", "health care", "hospital", "patients", "physicians", "nurses"],
    "E-commerce": ["e-commerce", "ecommerce", "online shopping", "online retail"],
    "Firms/Organizations": ["firms", "organizations", "companies", "enterprises", "corporations"],
    "Platform Workers": ["platform users", "gig workers", "crowdworkers", "crowdsourcing"],
    "General Public": ["general public", "national sample", "representative sample"],
    "Cross-Cultural": ["cross-cultural", "cross-national", "multi-country"],
}

TOPIC_AREAS = {
    "Digital Transformation": ["digital transformation", "digitization", "digitalization"],
    "AI/ML": ["artificial intelligence", "machine learning", "deep learning", "neural network", "ai adoption"],
    "Blockchain": ["blockchain", "cryptocurrency", "smart contract", "distributed ledger"],
    "Cybersecurity": ["cybersecurity", "information security", "privacy", "data breach", "phishing"],
    "Social Media": ["social media", "social network", "facebook", "twitter", "instagram", "tiktok"],
    "E-Commerce": ["e-commerce", "ecommerce", "online shopping", "online purchase"],
    "IT Governance": ["it governance", "it management", "cio", "it strategy"],
    "Knowledge Mgmt": ["knowledge management", "knowledge sharing", "knowledge transfer"],
    "IS Development": ["software development", "agile", "systems development", "devops"],
    "Health IT": ["health it", "electronic health", "telemedicine", "health informatics", "mhealth"],
    "IT Value": ["it value", "business value of it", "it investment", "it payoff"],
    "Cloud": ["cloud computing", "saas", "cloud adoption"],
    "Mobile": ["mobile", "smartphone", "m-commerce", "mobile app"],
    "ERP": ["enterprise resource planning", "erp"],
    "Analytics/Big Data": ["business analytics", "big data", "data analytics", "predictive analytics"],
    "IT Outsourcing": ["outsourcing", "offshoring", "vendor"],
    "Virtual Team": ["virtual team", "remote work", "distributed team", "telework"],
    "Platform/Ecosystem": ["platform", "ecosystem", "two-sided", "multi-sided"],
    "Gamification": ["gamification", "game", "serious game"],
    "Sharing Economy": ["sharing economy", "uber", "airbnb", "collaborative consumption"],
    "FinTech": ["fintech", "financial technology", "digital payment", "mobile banking"],
    "IS Ethics/AI Ethics": ["ethics", "ethical", "responsible ai", "algorithmic bias"],
    "User Behavior": ["user behavior", "technology use", "adoption", "continuance"],
    "IT Strategy": ["competitive advantage", "strategic", "strategic alignment"],
    "Innovation": ["innovation", "innovative", "disruptive"],
}

def detect(text, keyword_dict):
    if not text:
        return []
    text_lower = text.lower()
    found = []
    for category, keywords in keyword_dict.items():
        for kw in keywords:
            if kw in text_lower:
                found.append(category)
                break
    return found

def reconstruct_abstract(inv):
    if not inv:
        return ""
    words = []
    for w, positions in inv.items():
        for pos in positions:
            words.append((pos, w))
    words.sort()
    return " ".join(w for _, w in words)

print("Loading data...")
with open("full_papers.json", "r", encoding="utf-8") as f:
    all_data = json.load(f)

print(f"Total papers: {sum(len(p) for p in all_data.values())}")

# Analyze
papers_analyzed = []
theory_stats = {}
method_stats = {}
topic_stats = {}
sample_stats = {}
theory_method = {}
theory_topic = {}
topic_year = {}
topic_journal = {}

for journal, papers in all_data.items():
    for p in papers:
        abstract = reconstruct_abstract(p.get("abstract_inverted_index"))
        title = (p.get("title") or "").strip()
        combined = (title + " " + abstract).lower()
        year = p.get("publication_year")
        
        theories = detect(combined, THEORY_KEYWORDS)
        methods = detect(combined, METHOD_KEYWORDS)
        samples = detect(combined, SAMPLE_KEYWORDS)
        topics = detect(combined, TOPIC_AREAS)
        
        entry = {
            "title": title,
            "year": year,
            "citations": p.get("cited_by_count", 0),
            "journal": journal,
            "theories": theories,
            "methods": methods,
            "samples": samples,
            "topics": topics,
        }
        papers_analyzed.append(entry)
        
        for theory in theories:
            if theory not in theory_stats:
                theory_stats[theory] = {"total": 0, "by_year": {}, "by_journal": {}, "by_method": {}}
            theory_stats[theory]["total"] += 1
            theory_stats[theory]["by_year"][year] = theory_stats[theory]["by_year"].get(year, 0) + 1
            theory_stats[theory]["by_journal"][journal] = theory_stats[theory]["by_journal"].get(journal, 0) + 1
            for method in methods:
                theory_stats[theory]["by_method"][method] = theory_stats[theory]["by_method"].get(method, 0) + 1
                theory_method[theory + "|" + method] = theory_method.get(theory + "|" + method, 0) + 1
            for topic in topics:
                theory_topic[theory + "|" + topic] = theory_topic.get(theory + "|" + topic, 0) + 1
        
        for method in methods:
            if method not in method_stats:
                method_stats[method] = {"total": 0, "by_year": {}, "by_journal": {}}
            method_stats[method]["total"] += 1
            method_stats[method]["by_year"][year] = method_stats[method]["by_year"].get(year, 0) + 1
            method_stats[method]["by_journal"][journal] = method_stats[method]["by_journal"].get(journal, 0) + 1
        
        for topic in topics:
            if topic not in topic_stats:
                topic_stats[topic] = {"total": 0, "by_year": {}, "by_journal": {}}
            topic_stats[topic]["total"] += 1
            topic_stats[topic]["by_year"][year] = topic_stats[topic]["by_year"].get(year, 0) + 1
            topic_stats[topic]["by_journal"][journal] = topic_stats[topic]["by_journal"].get(journal, 0) + 1
        
        for sample in samples:
            if sample not in sample_stats:
                sample_stats[sample] = {"total": 0, "by_year": {}, "by_journal": {}}
            sample_stats[sample]["total"] += 1
            sample_stats[sample]["by_year"][year] = sample_stats[sample]["by_year"].get(year, 0) + 1
            sample_stats[sample]["by_journal"][journal] = sample_stats[sample]["by_journal"].get(journal, 0) + 1

# Save
result = {
    "metadata": {
        "total_papers": len(papers_analyzed),
        "by_journal": {j: len(p) for j, p in all_data.items()},
        "period": "2015-2025"
    },
    "papers": papers_analyzed,
    "summary": {
        "theories": theory_stats,
        "methods": method_stats,
        "topics": topic_stats,
        "samples": sample_stats,
        "theory_method": theory_method,
        "theory_topic": theory_topic,
    }
}

with open("topic_map_db.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

# Print
print("\n" + "=" * 60)
print("📊 选题地图分析结果")
print("=" * 60)

print("\n🔥 TOP 20 领域 (按论文量):")
for topic, stats in sorted(topic_stats.items(), key=lambda x: x[1]["total"], reverse=True)[:20]:
    years = stats["by_year"]
    recent = sum(years.get(y, 0) for y in [2023, 2024, 2025])
    older = sum(years.get(y, 0) for y in [2015, 2016, 2017])
    if recent > older * 1.8:
        trend = " 🔥🔥 RISING FAST"
    elif recent > older * 1.2:
        trend = " 📈 Rising"
    elif recent < older * 0.5:
        trend = " 📉 Declining"
    elif recent < older * 0.8:
        trend = " ↘️ Slight decline"
    else:
        trend = " ➡️ Stable"
    print(f"  {stats['total']:3d} | {topic}{trend}")

print("\n🔬 TOP 理论:")
for theory, stats in sorted(theory_stats.items(), key=lambda x: x[1]["total"], reverse=True)[:15]:
    print(f"  {stats['total']:3d} | {theory}")

print("\n📋 方法分布:")
for method, stats in sorted(method_stats.items(), key=lambda x: x[1]["total"], reverse=True):
    pct = stats['total'] / len(papers_analyzed) * 100
    print(f"  {stats['total']:3d} ({pct:4.1f}%) | {method}")

print("\n👥 样本分布:")
for sample, stats in sorted(sample_stats.items(), key=lambda x: x[1]["total"], reverse=True):
    print(f"  {stats['total']:3d} | {sample}")

# Find gaps
print("\n🎯 选题机会 (理论×领域 空白):")
explored = set()
for paper in papers_analyzed:
    for t in paper["theories"]:
        for tp in paper["topics"]:
            explored.add((t, tp))

gaps = []
for theory in THEORY_KEYWORDS:
    for topic in TOPIC_AREAS:
        if (theory, topic) not in explored:
            gaps.append((theory, topic))

# Sort by popularity of the topic
topic_pop = {t: s["total"] for t, s in topic_stats.items()}
theory_pop = {t: s["total"] for t, s in theory_stats.items()}

gaps_scored = []
for theory, topic in gaps:
    score = topic_pop.get(topic, 0) + theory_pop.get(theory, 0)
    gaps_scored.append((score, theory, topic))

gaps_scored.sort(reverse=True)
print(f"  共发现 {len(gaps)} 个未被探索的组合")
print(f"\n  Top 20 值得探索的空白 (热门理论+热门领域):")
for score, theory, topic in gaps_scored[:20]:
    print(f"    {theory} × {topic} (热度分: {score})")

print(f"\n✅ 数据已保存到 topic_map_db.json")
