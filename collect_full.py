#!/usr/bin/env python3
"""
Collect MORE papers from OpenAlex - full analysis for research topic map
"""
import json
import re
import time
import urllib.request
import urllib.parse
import ssl

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

JOURNALS = {
    "MISQ": "S57293258",
    "ISR": "S202812398", 
    "JMIS": "S9954729",
    "JAIS": "S30879505"
}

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
    "Survey/Questionnaire": ["survey", "questionnaire", "self-report", "likert scale", "structural equation", "sem", "pls", "partial least"],
    "Experiment": ["experiment", "experimental", "treatment", "control group", "randomized", "between-subjects", "within-subjects"],
    "Archival/Secondary Data": ["archival data", "secondary data", "panel data", "longitudinal data", "financial data", "stock", "market data"],
    "Case Study": ["case study", "case research", "interview", "grounded theory"],
    "Text Mining/NLP": ["text mining", "natural language processing", "nlp", "sentiment analysis", "topic modeling", "machine learning", "deep learning"],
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
    "Managers": ["managers", "executives", "senior management", "ceo", "cio"],
    "Healthcare": ["healthcare", "health care", "hospital", "patients", "physicians", "nurses"],
    "E-commerce": ["e-commerce", "ecommerce", "online shopping", "online retail"],
    "Firm/Organization": ["firms", "organizations", "companies", "enterprises", "corporations"],
    "Platform Users": ["platform users", "gig workers", "crowdworkers", "crowdsourcing"],
    "General Public": ["general public", "national sample", "representative sample"],
    "Cross-Cultural": ["cross-cultural", "cross-national", "multi-country"],
}

# Topic areas
TOPIC_AREAS = {
    "Digital Transformation": ["digital transformation", "digitization", "digitalization"],
    "AI/Machine Learning": ["artificial intelligence", "machine learning", "deep learning", "neural network", "ai adoption"],
    "Blockchain": ["blockchain", "cryptocurrency", "smart contract", "distributed ledger"],
    "Cybersecurity": ["cybersecurity", "information security", "privacy", "data breach", "phishing"],
    "Social Media": ["social media", "social network", "facebook", "twitter", "instagram", "tiktok"],
    "E-Commerce": ["e-commerce", "ecommerce", "online shopping", "online purchase"],
    "IT Governance": ["it governance", "it management", "cio", "it strategy"],
    "Knowledge Management": ["knowledge management", "knowledge sharing", "knowledge transfer"],
    "IS Development": ["software development", "agile", "systems development", "devops"],
    "Health IT": ["health it", "electronic health", "telemedicine", "health informatics", "mhealth"],
    "IT Value": ["it value", "business value of it", "it investment", "it payoff"],
    "Cloud Computing": ["cloud computing", "saas", "cloud adoption"],
    "Mobile": ["mobile", "smartphone", "m-commerce", "mobile app"],
    "ERP": ["enterprise resource planning", "erp"],
    "Business Analytics": ["business analytics", "big data", "data analytics", "predictive analytics"],
    "IT Outsourcing": ["outsourcing", "offshoring", "vendor"],
    "Virtual Team": ["virtual team", "remote work", "distributed team", "telework"],
    "Platform/Ecosystem": ["platform", "ecosystem", "two-sided", "multi-sided"],
    "Gamification": ["gamification", "game", "serious game"],
    "Sharing Economy": ["sharing economy", "uber", "airbnb", "collaborative consumption"],
    "FinTech": ["fintech", "financial technology", "digital payment", "mobile banking"],
    "IS Ethics": ["ethics", "ethical", "responsible ai", "algorithmic bias"],
    "User Behavior": ["user behavior", "technology use", "adoption", "continuance"],
    "IT and Strategy": ["competitive advantage", "strategic", "strategic alignment"],
    "Innovation": ["innovation", "innovative", "disruptive"],
}

def fetch_papers(source_id, journal_name, year_start=2015, year_end=2025):
    """Fetch papers - more comprehensive"""
    all_papers = []
    per_page = 100
    
    for year in range(year_end, year_start - 1, -1):
        params = {
            "filter": f"primary_location.source.id:{source_id},publication_year:{year},has_abstract:true",
            "sort": "cited_by_count:desc",
            "per_page": str(per_page),
            "select": "id,title,publication_year,cited_by_count,abstract_inverted_index,topics,keywords,doi"
        }
        
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        print(f"  {journal_name} {year}...", end=" ", flush=True)
        
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "OpenClaw Research Bot"})
            with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
                data = json.loads(resp.read().decode())
                papers = data.get("results", [])
                count = data.get("meta", {}).get("count", 0)
                all_papers.extend(papers)
                print(f"{len(papers)}/{count}")
                time.sleep(0.5)
        except Exception as e:
            print(f"Error: {e}")
            time.sleep(2)
    
    return all_papers

def reconstruct_abstract(inv):
    if not inv:
        return ""
    words = []
    for w, positions in inv.items():
        for pos in positions:
            words.append((pos, w))
    words.sort()
    return " ".join(w for _, w in words)

def detect_keywords(text, keyword_dict):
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

def main():
    print("=" * 60)
    print("顶刊选题地图 - 全量数据收集")
    print("=" * 60)
    
    all_data = {}
    
    for journal_name, source_id in JOURNALS.items():
        print(f"\n{journal_name}:")
        papers = fetch_papers(source_id, journal_name)
        all_data[journal_name] = papers
        print(f"  Total: {len(papers)} papers")
    
    # Save raw
    with open("full_papers.json", "w", encoding="utf-8") as f:
        json.dump(all_data, f, ensure_ascii=False, indent=2)
    
    print(f"\nTotal papers: {sum(len(p) for p in all_data.values())}")
    
    # Analyze
    print("\nAnalyzing...")
    results = {
        "metadata": {
            "total_papers": sum(len(p) for p in all_data.values()),
            "journals": list(all_data.keys()),
            "period": "2015-2025",
            "by_journal": {j: len(p) for j, p in all_data.items()}
        },
        "papers": []
    }
    
    for journal, papers in all_data.items():
        for p in papers:
            abstract = reconstruct_abstract(p.get("abstract_inverted_index"))
            title = p.get("title") or ""
            combined = (title + " " + abstract).lower()
            
            entry = {
                "title": title,
                "year": p.get("publication_year"),
                "citations": p.get("cited_by_count", 0),
                "journal": journal,
                "doi": p.get("doi"),
                "theories": detect_keywords(combined, THEORY_KEYWORDS),
                "methods": detect_keywords(combined, METHOD_KEYWORDS),
                "samples": detect_keywords(combined, SAMPLE_KEYWORDS),
                "topics": detect_keywords(combined, TOPIC_AREAS),
            }
            results["papers"].append(entry)
    
    # Build summary stats
    print("Building summary...")
    theory_stats = {}
    method_stats = {}
    topic_stats = {}
    sample_stats = {}
    theory_method = {}
    theory_topic = {}
    
    for paper in results["papers"]:
        year = paper["year"]
        journal = paper["journal"]
        
        for theory in paper["theories"]:
            if theory not in theory_stats:
                theory_stats[theory] = {"total": 0, "by_year": {}, "by_journal": {}, "by_method": {}}
            theory_stats[theory]["total"] += 1
            theory_stats[theory]["by_year"][year] = theory_stats[theory]["by_year"].get(year, 0) + 1
            theory_stats[theory]["by_journal"][journal] = theory_stats[theory]["by_journal"].get(journal, 0) + 1
            
            for method in paper["methods"]:
                theory_stats[theory]["by_method"][method] = theory_stats[theory]["by_method"].get(method, 0) + 1
                
                key = theory + "|" + method
                theory_method[key] = theory_method.get(key, 0) + 1
            
            for topic in paper["topics"]:
                key = theory + "|" + topic
                theory_topic[key] = theory_topic.get(key, 0) + 1
        
        for method in paper["methods"]:
            if method not in method_stats:
                method_stats[method] = {"total": 0, "by_year": {}, "by_journal": {}}
            method_stats[method]["total"] += 1
            method_stats[method]["by_year"][year] = method_stats[method]["by_year"].get(year, 0) + 1
            method_stats[method]["by_journal"][journal] = method_stats[method]["by_journal"].get(journal, 0) + 1
        
        for topic in paper["topics"]:
            if topic not in topic_stats:
                topic_stats[topic] = {"total": 0, "by_year": {}, "by_journal": {}}
            topic_stats[topic]["total"] += 1
            topic_stats[topic]["by_year"][year] = topic_stats[topic]["by_year"].get(year, 0) + 1
            topic_stats[topic]["by_journal"][journal] = topic_stats[topic]["by_journal"].get(journal, 0) + 1
        
        for sample in paper["samples"]:
            if sample not in sample_stats:
                sample_stats[sample] = {"total": 0, "by_year": {}, "by_journal": {}}
            sample_stats[sample]["total"] += 1
            sample_stats[sample]["by_year"][year] = sample_stats[sample]["by_year"].get(year, 0) + 1
            sample_stats[sample]["by_journal"][journal] = sample_stats[sample]["by_journal"].get(journal, 0) + 1
    
    results["summary"] = {
        "theories": theory_stats,
        "methods": method_stats,
        "topics": topic_stats,
        "samples": sample_stats,
        "theory_method_matrix": theory_method,
        "theory_topic_matrix": theory_topic,
    }
    
    with open("topic_map_db.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)
    
    # Print summary
    print("\n" + "=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)
    
    print("\n📈 Top Topics (most studied):")
    for topic, stats in sorted(topic_stats.items(), key=lambda x: x[1]["total"], reverse=True)[:15]:
        trend = ""
        years = stats["by_year"]
        if len(years) >= 3:
            recent = sum(years.get(y, 0) for y in [2023, 2024, 2025])
            older = sum(years.get(y, 0) for y in [2015, 2016, 2017])
            if recent > older * 1.5:
                trend = " 🔥 RISING"
            elif recent < older * 0.5:
                trend = " 📉 DECLINING"
        print(f"  {topic}: {stats['total']} papers{trend}")
    
    print("\n🔬 Top Theories:")
    for theory, stats in sorted(theory_stats.items(), key=lambda x: x[1]["total"], reverse=True)[:15]:
        print(f"  {theory}: {stats['total']} papers")
    
    print("\n📋 Top Methods:")
    for method, stats in sorted(method_stats.items(), key=lambda x: x[1]["total"], reverse=True)[:10]:
        print(f"  {method}: {stats['total']} papers")
    
    print("\n👥 Top Samples:")
    for sample, stats in sorted(sample_stats.items(), key=lambda x: x[1]["total"], reverse=True)[:10]:
        print(f"  {sample}: {stats['total']} papers")
    
    # Find gaps
    print("\n🎯 POTENTIAL GAPS (under-explored):")
    all_topics = list(TOPIC_AREAS.keys())
    all_theories = list(THEORY_KEYWORDS.keys())
    
    explored_combos = set()
    for paper in results["papers"]:
        for t in paper["theories"]:
            for tp in paper["topics"]:
                explored_combos.add((t, tp))
    
    gaps = []
    for theory in all_theories:
        for topic in all_topics:
            if (theory, topic) not in explored_combos:
                gaps.append((theory, topic))
    
    print(f"  Found {len(gaps)} unexplored theory-topic combinations")
    for theory, topic in gaps[:20]:
        print(f"  - {theory} × {topic}")

if __name__ == "__main__":
    main()
