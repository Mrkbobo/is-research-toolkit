#!/usr/bin/env python3
"""
Deep analysis of IS papers - extract variables, mediators, moderators
Build theory-variable relationship database
"""
import json
import re
from collections import defaultdict

def reconstruct_abstract(inverted_index):
    if not inverted_index:
        return ""
    word_positions = []
    for word, positions in inverted_index.items():
        for pos in positions:
            word_positions.append((pos, word))
    word_positions.sort()
    return " ".join(w for _, w in word_positions)

# Common IS variable names (will be expanded based on data)
VARIABLE_LEXICON = {
    # TAM variables
    "perceived usefulness": "PU",
    "perceived ease of use": "PEOU", 
    "behavioral intention": "BI",
    "actual use": "AU",
    "attitude toward use": "ATT",
    # UTAUT variables
    "performance expectancy": "PE",
    "effort expectancy": "EE",
    "social influence": "SI",
    "facilitating conditions": "FC",
    "hedonic motivation": "HM",
    "price value": "PV",
    "habit": "HAB",
    # Trust variables
    "trust": "TRUST",
    "trusting beliefs": "TRUST",
    "perceived risk": "RISK",
    # IS Success variables
    "system quality": "SYS_Q",
    "information quality": "INFO_Q",
    "service quality": "SERV_Q",
    "user satisfaction": "SAT",
    "net benefits": "NB",
    "use/intention to use": "USE",
    # ECM variables
    "confirmation": "CONF",
    "satisfaction": "SAT",
    "continuance intention": "CI",
    # Common constructs
    "perceived enjoyment": "ENJ",
    "flow experience": "FLOW",
    "perceived security": "SEC",
    "perceived privacy": "PRIV",
    "perceived credibility": "CRED",
    "computer self-efficacy": "CSE",
    "perceived behavioral control": "PBC",
    "subjective norm": "SN",
    "relative advantage": "RA",
    "complexity": "COMPX",
    "compatibility": "COMPAT",
    "organizational support": "OS",
    "top management support": "TMS",
    "perceived organizational support": "POS",
    "job satisfaction": "JSAT",
    "task characteristics": "TASK",
    "technology characteristics": "TECH",
    "individual characteristics": "IND",
    "perceived value": "PV",
    "satisfaction": "SAT",
    "loyalty": "LOY",
    "engagement": "ENG",
    "adoption": "ADOPT",
    "continuance": "CONT",
    "usage": "USE",
    "performance": "PERF",
    "productivity": "PROD",
    "knowledge sharing": "KS",
    "innovation": "INNOV",
    "digital transformation": "DT",
    "platform governance": "PG",
    "network effects": "NE",
    "user generated content": "UGC",
    "electronic word of mouth": "eWOM",
    "perceived authenticity": "AUTH",
    "perceived transparency": "TRANS",
    "perceived interactivity": "INTER",
    "perceived personalization": "PERS",
    "social presence": "SP",
    "media richness": "MR",
    "task technology fit": "TTF",
    "cognitive absorption": "CA",
    "flow": "FLOW",
}

THEORY_KEYWORDS = {
    "Technology Acceptance Model (TAM)": {
        "keywords": ["technology acceptance model", "tam", "perceived usefulness", "perceived ease of use"],
        "core_vars": ["perceived usefulness", "perceived ease of use", "attitude", "behavioral intention", "actual use"],
    },
    "UTAUT/UTAUT2": {
        "keywords": ["utaut", "unified theory of acceptance", "performance expectancy", "effort expectancy"],
        "core_vars": ["performance expectancy", "effort expectancy", "social influence", "facilitating conditions", "behavioral intention", "use behavior"],
    },
    "Task-Technology Fit (TTF)": {
        "keywords": ["task-technology fit", "ttf"],
        "core_vars": ["task characteristics", "technology characteristics", "task technology fit", "performance impact"],
    },
    "Expectation-Confirmation Model (ECM)": {
        "keywords": ["expectation-confirmation", "ecm", "post-acceptance", "confirmation"],
        "core_vars": ["perceived usefulness", "confirmation", "satisfaction", "continuance intention"],
    },
    "DeLone & McLean IS Success": {
        "keywords": ["is success model", "delone", "mclean", "system quality", "information quality"],
        "core_vars": ["system quality", "information quality", "service quality", "use", "user satisfaction", "net benefits"],
    },
    "Social Cognitive Theory (SCT)": {
        "keywords": ["social cognitive theory", "self-efficacy", "outcome expectations"],
        "core_vars": ["self-efficacy", "outcome expectations", "behavior"],
    },
    "Theory of Planned Behavior (TPB)": {
        "keywords": ["theory of planned behavior", "tpb", "subjective norm", "perceived behavioral control"],
        "core_vars": ["attitude", "subjective norm", "perceived behavioral control", "behavioral intention", "behavior"],
    },
    "Diffusion of Innovation (DOI)": {
        "keywords": ["diffusion of innovation", "doi", "relative advantage", "compatibility", "complexity"],
        "core_vars": ["relative advantage", "compatibility", "complexity", "trialability", "observability", "adoption"],
    },
    "Protection Motivation Theory (PMT)": {
        "keywords": ["protection motivation", "pmt", "threat appraisal", "coping appraisal"],
        "core_vars": ["perceived severity", "perceived vulnerability", "response efficacy", "self-efficacy", "protection motivation"],
    },
    "Uses and Gratifications": {
        "keywords": ["uses and gratifications", "gratification"],
        "core_vars": ["gratifications sought", "gratifications obtained", "media use"],
    },
    "Social Exchange Theory": {
        "keywords": ["social exchange theory", "reciprocity", "social exchange"],
        "core_vars": ["perceived benefits", "perceived costs", "trust", "commitment", "reciprocity"],
    },
    "Institutional Theory": {
        "keywords": ["institutional theory", "institutional pressure", "coercive", "mimetic", "normative"],
        "core_vars": ["coercive pressure", "mimetic pressure", "normative pressure", "institutional isomorphism", "adoption"],
    },
    "Resource-Based View (RBV)": {
        "keywords": ["resource-based view", "rbv", "competitive advantage", "capability"],
        "core_vars": ["resources", "capabilities", "competitive advantage", "firm performance"],
    },
    "Transaction Cost Theory": {
        "keywords": ["transaction cost", "transaction cost economics", "tce"],
        "core_vars": ["asset specificity", "uncertainty", "frequency", "transaction costs", "governance choice"],
    },
    "Agency Theory": {
        "keywords": ["agency theory", "principal-agent", "information asymmetry"],
        "core_vars": ["information asymmetry", "adverse selection", "moral hazard", "incentive alignment", "monitoring"],
    },
    "Signaling Theory": {
        "keywords": ["signaling theory", "signal quality", "signal"],
        "core_vars": ["signal quality", "signal credibility", "perceived quality"],
    },
    "Elaboration Likelihood Model (ELM)": {
        "keywords": ["elaboration likelihood", "elm", "central route", "peripheral route"],
        "core_vars": ["argument quality", "source credibility", "elaboration likelihood", "attitude change"],
    },
    "Cognitive Load Theory": {
        "keywords": ["cognitive load", "mental effort"],
        "core_vars": ["intrinsic load", "extraneous load", "germane load", "performance"],
    },
    "Flow Theory": {
        "keywords": ["flow theory", "flow experience", "flow state", "telepresence"],
        "core_vars": ["challenge-skill balance", "clear goals", "immediate feedback", "flow", "enjoyment"],
    },
    "Trust Theory": {
        "keywords": ["trust", "trusting beliefs", "trustworthiness", "benevolence", "integrity", "competence"],
        "core_vars": ["benevolence", "integrity", "competence", "trust", "risk", "intention"],
    },
    "Stimulus-Organism-Response (S-O-R)": {
        "keywords": ["stimulus-organism-response", "s-o-r", "sor model"],
        "core_vars": ["stimulus", "organism", "response", "emotional state", "cognitive state"],
    },
    "Media Richness Theory": {
        "keywords": ["media richness", "richness theory"],
        "core_vars": ["media richness", "feedback immediacy", "multiple cues", "language variety", "performance"],
    },
    "Social Presence Theory": {
        "keywords": ["social presence"],
        "core_vars": ["social presence", "intimacy", "immediacy", "media choice"],
    },
    "Justice Theory": {
        "keywords": ["justice theory", "distributive justice", "procedural justice", "interactional justice"],
        "core_vars": ["distributive justice", "procedural justice", "interactional justice", "satisfaction", "commitment"],
    },
}

def extract_variables_from_abstract(abstract):
    """Extract potential variable names from abstract text"""
    if not abstract:
        return []
    
    abstract_lower = abstract.lower()
    found_vars = []
    
    for var_name, abbreviation in VARIABLE_LEXICON.items():
        if var_name.lower() in abstract_lower:
            found_vars.append({"name": var_name, "abbreviation": abbreviation})
    
    # Also look for capitalized constructs or specific patterns
    # Look for patterns like "X mediates the relationship between A and B"
    mediate_pattern = r'(\w[\w\s]+)\s+mediates?\s+(?:the\s+)?relationship\s+between\s+(\w[\w\s]+)\s+and\s+(\w[\w\s]+)'
    matches = re.findall(mediate_pattern, abstract_lower)
    for m in matches:
        found_vars.append({"name": m[0].strip(), "role": "mediator"})
        found_vars.append({"name": m[1].strip(), "role": "IV"})
        found_vars.append({"name": m[2].strip(), "role": "DV"})
    
    # Look for moderation patterns
    mod_pattern = r'(\w[\w\s]+)\s+moderates?\s+(?:the\s+)?(?:relationship|effect)\s+between\s+(\w[\w\s]+)\s+and\s+(\w[\w\s]+)'
    matches = re.findall(mod_pattern, abstract_lower)
    for m in matches:
        found_vars.append({"name": m[0].strip(), "role": "moderator"})
        found_vars.append({"name": m[1].strip(), "role": "IV"})
        found_vars.append({"name": m[2].strip(), "role": "DV"})
    
    return found_vars

def detect_moderators_mediators(abstract):
    """Detect mediator and moderator roles"""
    if not abstract:
        return {"mediator": False, "moderator": False}
    
    abstract_lower = abstract.lower()
    
    mediator_signals = [
        "mediat", "mediator", "mediation", "indirect effect", 
        "intervening", "mechanism", "mediating role", "mediates"
    ]
    moderator_signals = [
        "moderat", "moderator", "moderation", "interaction effect",
        "boundary condition", "contingency", "moderating role", "moderates"
    ]
    
    has_mediator = any(s in abstract_lower for s in mediator_signals)
    has_moderator = any(s in abstract_lower for s in moderator_signals)
    
    return {"mediator": has_mediator, "moderator": has_moderator}

def main():
    print("Loading raw papers data...")
    with open("raw_papers.json", "r", encoding="utf-8") as f:
        raw_data = json.load(f)
    
    # Build comprehensive database
    theory_relations = defaultdict(lambda: {
        "papers": [],
        "variables": defaultdict(int),
        "mediators": defaultdict(int),
        "moderators": defaultdict(int),
        "common_mediators": [],
        "common_moderators": [],
        "journals": set(),
        "years": [],
    })
    
    # Variable-centric database
    variable_relations = defaultdict(lambda: {
        "theories": set(),
        "as_mediator_in": defaultdict(int),
        "as_moderator_in": defaultdict(int),
        "co_occurs_with": defaultdict(int),
        "papers": [],
        "journals": set(),
    })
    
    total_processed = 0
    total_with_theory = 0
    
    for journal, papers in raw_data.items():
        for paper in papers:
            abstract = reconstruct_abstract(paper.get("abstract_inverted_index"))
            if not abstract:
                continue
            
            total_processed += 1
            abstract_lower = abstract.lower()
            
            # Detect theories
            detected_theories = []
            for theory, info in THEORY_KEYWORDS.items():
                for kw in info["keywords"]:
                    if kw in abstract_lower:
                        detected_theories.append(theory)
                        break
            
            if not detected_theories:
                continue
            
            total_with_theory += 1
            
            # Detect variables
            variables = extract_variables_from_abstract(abstract)
            mediation_moderation = detect_moderators_mediators(abstract)
            
            paper_entry = {
                "title": paper.get("title", ""),
                "year": paper.get("publication_year"),
                "citations": paper.get("cited_by_count", 0),
                "journal": journal,
                "theories": detected_theories,
                "variables": [v["name"] for v in variables],
                "has_mediator": mediation_moderation["mediator"],
                "has_moderator": mediation_moderation["moderator"],
            }
            
            # Update theory relations
            for theory in detected_theories:
                tr = theory_relations[theory]
                tr["papers"].append(paper_entry)
                tr["journals"].add(journal)
                tr["years"].append(paper.get("publication_year"))
                
                if mediation_moderation["mediator"]:
                    tr["common_mediators"].append(paper_entry)
                if mediation_moderation["moderator"]:
                    tr["common_moderators"].append(paper_entry)
                
                for v in variables:
                    tr["variables"][v["name"]] += 1
            
            # Update variable relations
            var_names = [v["name"] for v in variables]
            for v in variables:
                vr = variable_relations[v["name"]]
                vr["theories"].update(detected_theories)
                vr["papers"].append(paper_entry)
                vr["journals"].add(journal)
                
                for other_v in var_names:
                    if other_v != v["name"]:
                        vr["co_occurs_with"][other_v] += 1
    
    # Build final database
    final_db = {
        "metadata": {
            "total_papers": total_processed,
            "papers_with_theory": total_with_theory,
            "journals": list(raw_data.keys()),
            "period": "2015-2025",
        },
        "theories": {},
        "variables": {},
    }
    
    # Process theory data
    for theory, data in theory_relations.items():
        # Find top mediators and moderators
        mediator_vars = defaultdict(int)
        moderator_vars = defaultdict(int)
        
        for paper in data["papers"]:
            if paper["has_mediator"]:
                for v in paper["variables"]:
                    mediator_vars[v] += 1
            if paper["has_moderator"]:
                for v in paper["variables"]:
                    moderator_vars[v] += 1
        
        final_db["theories"][theory] = {
            "paper_count": len(data["papers"]),
            "journals": list(data["journals"]),
            "year_range": [min(data["years"]), max(data["years"])] if data["years"] else [],
            "top_variables": sorted(data["variables"].items(), key=lambda x: x[1], reverse=True)[:15],
            "mediation_papers": len(data["common_mediators"]),
            "moderation_papers": len(data["common_moderators"]),
            "top_mediator_candidates": sorted(mediator_vars.items(), key=lambda x: x[1], reverse=True)[:10],
            "top_moderator_candidates": sorted(moderator_vars.items(), key=lambda x: x[1], reverse=True)[:10],
            "core_variables": THEORY_KEYWORDS.get(theory, {}).get("core_vars", []),
        }
    
    # Process variable data
    for var, data in variable_relations.items():
        final_db["variables"][var] = {
            "paper_count": len(data["papers"]),
            "theories": list(data["theories"]),
            "journals": list(data["journals"]),
            "top_co_variables": sorted(data["co_occurs_with"].items(), key=lambda x: x[1], reverse=True)[:10],
        }
    
    # Save
    with open("theory_relationship_db.json", "w", encoding="utf-8") as f:
        json.dump(final_db, f, ensure_ascii=False, indent=2)
    
    print(f"\nDatabase built!")
    print(f"Total papers processed: {total_processed}")
    print(f"Papers with theory match: {total_with_theory}")
    print(f"Theories found: {len(final_db['theories'])}")
    print(f"Variables found: {len(final_db['variables'])}")
    
    # Print top theories
    print("\n=== TOP THEORIES ===")
    for theory, data in sorted(final_db["theories"].items(), key=lambda x: x[1]["paper_count"], reverse=True)[:15]:
        print(f"{theory}: {data['paper_count']} papers (mediation: {data['mediation_papers']}, moderation: {data['moderation_papers']})")
        if data["top_variables"]:
            print(f"  Top vars: {', '.join(f'{v}({c})' for v, c in data['top_variables'][:5])}")
    
    # Print top variables
    print("\n=== TOP VARIABLES ===")
    for var, data in sorted(final_db["variables"].items(), key=lambda x: x[1]["paper_count"], reverse=True)[:20]:
        print(f"{var}: {data['paper_count']} papers, theories: {', '.join(data['theories'][:3])}")

if __name__ == "__main__":
    main()
