#!/usr/bin/env python3
"""
Collect IS papers from OpenAlex API for MISQ, ISR, JMIS, JAIS
Extract variables, mediators, moderators, theories
"""
import json
import re
import time
import urllib.request
import urllib.parse
import ssl

# Disable SSL verification for simplicity
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

JOURNALS = {
    "MISQ": "S57293258",
    "ISR": "S202812398",
    "JMIS": "S9954729",
    "JAIS": "S30879505"
}

# Common IS theories and their keywords
THEORY_PATTERNS = {
    "Technology Acceptance Model (TAM)": ["technology acceptance model", "tam", "perceived usefulness", "perceived ease of use"],
    "UTAUT/UTAUT2": ["utaut", "unified theory of acceptance", "performance expectancy", "effort expectancy", "social influence", "facilitating conditions"],
    "Task-Technology Fit (TTF)": ["task-technology fit", "ttf"],
    "Expectation-Confirmation Model (ECM)": ["expectation-confirmation", "ecm", "post-acceptance", "confirmation", "satisfaction continuance"],
    "DeLone & McLean IS Success": ["is success model", "delone", "mclean", "system quality", "information quality", "service quality", "net benefits"],
    "Social Cognitive Theory (SCT)": ["social cognitive theory", "self-efficacy", "outcome expectations"],
    "Theory of Planned Behavior (TPB)": ["theory of planned behavior", "tpb", "behavioral intention", "subjective norm", "perceived behavioral control"],
    "Diffusion of Innovation (DOI)": ["diffusion of innovation", "doi", "relative advantage", "compatibility", "complexity"],
    "Protection Motivation Theory (PMT)": ["protection motivation", "pmt", "threat appraisal", "coping appraisal", "perceived severity", "perceived vulnerability"],
    "Uses and Gratifications": ["uses and gratifications", "gratification"],
    "Social Exchange Theory": ["social exchange theory", "reciprocity", "social exchange"],
    "Institutional Theory": ["institutional theory", "institutional pressure", "coercive", "mimetic", "normative", "isomorphism"],
    "Resource-Based View (RBV)": ["resource-based view", "rbv", "competitive advantage", "resource", "capability"],
    "Transaction Cost Theory": ["transaction cost", "transaction cost economics", "tce"],
    "Agency Theory": ["agency theory", "principal-agent", "information asymmetry"],
    "Signaling Theory": ["signaling theory", "signal quality"],
    "Elaboration Likelihood Model (ELM)": ["elaboration likelihood", "elm", "central route", "peripheral route"],
    "Cognitive Load Theory": ["cognitive load", "mental effort"],
    "Flow Theory": ["flow theory", "flow experience", "flow state", "telepresence"],
    "Trust Theory": ["trust", "trusting beliefs", "trustworthiness", "benevolence", "integrity", "competence"],
    "Stimulus-Organism-Response (S-O-R)": ["stimulus-organism-response", "s-o-r", "sor model"],
    "Media Richness Theory": ["media richness", "richness theory"],
    "Social Presence Theory": ["social presence"],
    "Media Naturalness Theory": ["media naturalness"],
    "Computer-Mediated Communication": ["cmc", "computer-mediated communication"],
    "Normalization Process Theory": ["normalization process"],
    "Technology Threat Avoidance": ["threat avoidance", "avoidance motivation"],
    "Value-Based Adoption Model": ["value-based adoption", "perceived value"],
    "Cognitive Dissonance Theory": ["cognitive dissonance"],
    "Psychological Contract": ["psychological contract"],
    "Justice Theory": ["justice theory", "distributive justice", "procedural justice", "interactional justice"],
}

# Common mediator/moderator variable patterns
MEDIATOR_PATTERNS = [
    r"mediat(?:ing|ed|or|ion)",
    r"indirect effect",
    r"intervening variable",
    r"mechanism",
]

MODERATOR_PATTERNS = [
    r"moderat(?:ing|ed|or|ion)",
    r"interaction effect",
    r"boundary condition",
    r"contingency",
]

VARIABLE_PATTERNS = [
    r"independent variable",
    r"dependent variable",
    r"predictor",
    r"outcome",
    r"antecedent",
    r"consequence",
]

def fetch_papers(source_id, journal_name, year_start=2015, year_end=2025, per_page=50, pages=4):
    """Fetch papers from OpenAlex API"""
    all_papers = []
    
    for page in range(1, pages + 1):
        params = {
            "filter": f"primary_location.source.id:{source_id},publication_year:{year_start}-{year_end},has_abstract:true",
            "sort": "cited_by_count:desc",
            "per_page": str(per_page),
            "page": str(page),
            "select": "id,title,publication_year,cited_by_count,abstract_inverted_index,topics,keywords"
        }
        
        url = "https://api.openalex.org/works?" + urllib.parse.urlencode(params)
        print(f"  Fetching {journal_name} page {page}...")
        
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "OpenClaw Research Bot"})
            with urllib.request.urlopen(req, context=ctx, timeout=30) as resp:
                data = json.loads(resp.read().decode())
                papers = data.get("results", [])
                all_papers.extend(papers)
                print(f"    Got {len(papers)} papers (total: {len(all_papers)})")
                time.sleep(1)  # Rate limit
        except Exception as e:
            print(f"    Error: {e}")
            time.sleep(3)
    
    return all_papers

def reconstruct_abstract(inverted_index):
    """Reconstruct abstract from inverted index"""
    if not inverted_index:
        return ""
    
    word_positions = []
    for word, positions in inverted_index.items():
        for pos in positions:
            word_positions.append((pos, word))
    
    word_positions.sort()
    return " ".join(w for _, w in word_positions)

def extract_theories(abstract):
    """Extract theories mentioned in abstract"""
    if not abstract:
        return []
    
    abstract_lower = abstract.lower()
    found = []
    
    for theory, keywords in THEORY_PATTERNS.items():
        for kw in keywords:
            if kw.lower() in abstract_lower:
                found.append(theory)
                break
    
    return found

def extract_roles(abstract):
    """Extract mediator, moderator, IV, DV roles from abstract"""
    if not abstract:
        return {"mediators": [], "moderators": [], "variables": []}
    
    abstract_lower = abstract.lower()
    result = {"mediators": [], "moderators": [], "variables": []}
    
    for pattern in MEDIATOR_PATTERNS:
        if re.search(pattern, abstract_lower):
            result["mediators"].append(pattern)
    
    for pattern in MODERATOR_PATTERNS:
        if re.search(pattern, abstract_lower):
            result["moderators"].append(pattern)
    
    return result

def process_papers(all_data):
    """Process collected papers into theory database"""
    theory_db = {}
    variable_db = {}
    
    for journal, papers in all_data.items():
        for paper in papers:
            abstract = reconstruct_abstract(paper.get("abstract_inverted_index"))
            theories = extract_theories(abstract)
            roles = extract_roles(abstract)
            
            paper_info = {
                "title": paper.get("title", ""),
                "year": paper.get("publication_year"),
                "citations": paper.get("cited_by_count", 0),
                "journal": journal,
                "has_mediator": len(roles["mediators"]) > 0,
                "has_moderator": len(roles["moderators"]) > 0,
            }
            
            # Map theories to papers
            for theory in theories:
                if theory not in theory_db:
                    theory_db[theory] = {
                        "papers": [],
                        "journals": set(),
                        "years": [],
                        "mediator_papers": [],
                        "moderator_papers": [],
                    }
                
                theory_db[theory]["papers"].append(paper_info)
                theory_db[theory]["journals"].add(journal)
                theory_db[theory]["years"].append(paper["publication_year"])
                
                if paper_info["has_mediator"]:
                    theory_db[theory]["mediator_papers"].append(paper_info)
                if paper_info["has_moderator"]:
                    theory_db[theory]["moderator_papers"].append(paper_info)
    
    # Convert sets to lists for JSON
    for theory in theory_db:
        theory_db[theory]["journals"] = list(theory_db[theory]["journals"])
        theory_db[theory]["paper_count"] = len(theory_db[theory]["papers"])
        theory_db[theory]["mediator_count"] = len(theory_db[theory]["mediator_papers"])
        theory_db[theory]["moderator_count"] = len(theory_db[theory]["moderator_papers"])
    
    return theory_db

def main():
    print("=" * 60)
    print("IS Theory Database - Data Collection")
    print("Journals: MISQ, ISR, JMIS, JAIS")
    print("Period: 2015-2025")
    print("=" * 60)
    
    all_data = {}
    
    for journal_name, source_id in JOURNALS.items():
        print(f"\n📚 Collecting {journal_name}...")
        papers = fetch_papers(source_id, journal_name)
        all_data[journal_name] = papers
        print(f"  Total papers collected: {len(papers)}")
    
    # Save raw data
    print("\n💾 Saving raw data...")
    with open("raw_papers.json", "w", encoding="utf-8") as f:
        json.dump(all_data, f, ensure_ascii=False, indent=2)
    
    # Process into theory database
    print("🔬 Processing theories...")
    theory_db = process_papers(all_data)
    
    with open("theory_db.json", "w", encoding="utf-8") as f:
        # Convert for JSON serialization
        output = {}
        for theory, data in theory_db.items():
            output[theory] = {
                "paper_count": data["paper_count"],
                "journals": data["journals"],
                "mediator_count": data["mediator_count"],
                "moderator_count": data["moderator_count"],
                "years": data["years"],
                "sample_papers": [p["title"] for p in data["papers"][:5]],
            }
        json.dump(output, f, ensure_ascii=False, indent=2)
    
    print(f"\n✅ Done! Found {len(theory_db)} theories across {sum(len(p) for p in all_data.values())} papers")
    
    # Print summary
    print("\n📊 Theory Summary:")
    for theory, data in sorted(theory_db.items(), key=lambda x: x[1]["paper_count"], reverse=True)[:20]:
        print(f"  {theory}: {data['paper_count']} papers (mediation: {data['mediator_count']}, moderation: {data['moderator_count']})")

if __name__ == "__main__":
    main()
