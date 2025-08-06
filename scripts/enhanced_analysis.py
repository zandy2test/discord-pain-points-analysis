import json
import re
from collections import defaultdict, Counter
from datetime import datetime
import os

def load_discord_data(filepath):
    """Load the exported Discord JSON data"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def extract_and_analyze_messages(data):
    """Extract and deeply analyze user messages for pain points"""
    
    # First, let's see what we're working with
    print(f"Total messages in export: {len(data.get('messages', []))}")
    
    user_messages = []
    bot_messages = []
    
    for msg in data.get('messages', []):
        if msg.get('author', {}).get('isBot', False):
            bot_messages.append(msg)
        else:
            user_messages.append(msg)
    
    print(f"User messages: {len(user_messages)}")
    print(f"Bot messages: {len(bot_messages)}")
    
    # Analyze pain points with adjusted patterns
    pain_categories = {
        'API_AND_AUTHENTICATION': {
            'patterns': [
                r'api\s*(key|token|error)', r'rate\s*limit', r'authentication',
                r'unauthorized', r'401|403', r'access\s*denied', r'permission',
                r'quota', r'credit', r'billing', r'subscription'
            ],
            'messages': []
        },
        'INSTALLATION_AND_SETUP': {
            'patterns': [
                r'install', r'setup', r'configure', r'dependency',
                r'npm|pip|yarn', r'package', r'version', r'compatibility',
                r'requirements', r'missing\s*module', r'import\s*error'
            ],
            'messages': []
        },
        'ERRORS_AND_DEBUGGING': {
            'patterns': [
                r'error', r'bug', r'crash', r'fail', r'broke',
                r'doesn\'?t\s*work', r'not\s*working', r'issue', r'problem',
                r'stuck', r'help', r'debug', r'fix', r'solve'
            ],
            'messages': []
        },
        'CONTEXT_AND_MEMORY': {
            'patterns': [
                r'context', r'memory', r'token\s*limit', r'too\s*long',
                r'truncat', r'cut\s*off', r'forget', r'remember',
                r'conversation', r'history', r'session'
            ],
            'messages': []
        },
        'FEATURES_AND_CAPABILITIES': {
            'patterns': [
                r'can\'?t', r'unable', r'missing\s*feature', r'wish',
                r'should\s*be\s*able', r'why\s*doesn\'?t', r'support',
                r'feature\s*request', r'suggestion', r'improve'
            ],
            'messages': []
        },
        'PERFORMANCE': {
            'patterns': [
                r'slow', r'fast', r'speed', r'performance', r'lag',
                r'timeout', r'hang', r'freeze', r'response\s*time',
                r'latency', r'efficient'
            ],
            'messages': []
        },
        'DOCUMENTATION': {
            'patterns': [
                r'document', r'docs', r'tutorial', r'guide', r'example',
                r'how\s*to', r'learn', r'understand', r'explain',
                r'unclear', r'confus'
            ],
            'messages': []
        },
        'INTEGRATION': {
            'patterns': [
                r'integrat', r'connect', r'plugin', r'extension',
                r'vscode', r'ide', r'tool', r'workflow', r'automat',
                r'script', r'api\s*call'
            ],
            'messages': []
        }
    }
    
    # Analyze each user message
    for msg in user_messages:
        content = msg.get('content', '').lower()
        author = msg.get('author', {}).get('name', 'Unknown')
        
        for category, data in pain_categories.items():
            for pattern in data['patterns']:
                if re.search(pattern, content):
                    data['messages'].append({
                        'author': author,
                        'content': msg.get('content', ''),
                        'timestamp': msg.get('timestamp', ''),
                        'id': msg.get('id', '')
                    })
                    break  # Only add once per category
    
    # Print category statistics
    print("\n=== Pain Point Categories ===")
    for category, data in pain_categories.items():
        if len(data['messages']) > 0:
            print(f"{category}: {len(data['messages'])} messages")
    
    return user_messages, pain_categories

def identify_specific_problems(pain_categories):
    """Extract specific, actionable problems from the messages"""
    
    specific_problems = []
    
    # API and Authentication Issues
    api_msgs = pain_categories['API_AND_AUTHENTICATION']['messages']
    if len(api_msgs) > 5:
        specific_problems.append({
            'title': 'API Key Management System',
            'problem_statement': f'Users struggle with API key management ({len(api_msgs)} messages)',
            'evidence_count': len(api_msgs),
            'solution': 'Centralized API key vault with automatic rotation and usage monitoring',
            'complexity': 'Medium',
            'market_potential': 'High',
            'sample_issues': api_msgs[:3]
        })
    
    # Installation Problems
    install_msgs = pain_categories['INSTALLATION_AND_SETUP']['messages']
    if len(install_msgs) > 5:
        specific_problems.append({
            'title': 'One-Click Development Environment Setup',
            'problem_statement': f'Complex installation and setup process ({len(install_msgs)} messages)',
            'evidence_count': len(install_msgs),
            'solution': 'Automated development environment provisioner with dependency management',
            'complexity': 'Medium',
            'market_potential': 'Medium-High',
            'sample_issues': install_msgs[:3]
        })
    
    # Error and Debugging
    error_msgs = pain_categories['ERRORS_AND_DEBUGGING']['messages']
    if len(error_msgs) > 10:
        specific_problems.append({
            'title': 'AI-Powered Error Resolution Assistant',
            'problem_statement': f'Frequent errors and debugging difficulties ({len(error_msgs)} messages)',
            'evidence_count': len(error_msgs),
            'solution': 'Intelligent error analysis tool that suggests fixes based on context',
            'complexity': 'High',
            'market_potential': 'Very High',
            'sample_issues': error_msgs[:3]
        })
    
    # Context Management
    context_msgs = pain_categories['CONTEXT_AND_MEMORY']['messages']
    if len(context_msgs) > 5:
        specific_problems.append({
            'title': 'Smart Context Optimizer for LLMs',
            'problem_statement': f'Context window limitations affecting conversations ({len(context_msgs)} messages)',
            'evidence_count': len(context_msgs),
            'solution': 'Intelligent context compression and caching system',
            'complexity': 'High',
            'market_potential': 'High',
            'sample_issues': context_msgs[:3]
        })
    
    # Feature Requests
    feature_msgs = pain_categories['FEATURES_AND_CAPABILITIES']['messages']
    if len(feature_msgs) > 8:
        specific_problems.append({
            'title': 'AI Capabilities Marketplace',
            'problem_statement': f'Missing features and capabilities ({len(feature_msgs)} messages)',
            'evidence_count': len(feature_msgs),
            'solution': 'Plugin marketplace for AI tools and extensions',
            'complexity': 'Very High',
            'market_potential': 'Very High',
            'sample_issues': feature_msgs[:3]
        })
    
    # Performance Issues
    perf_msgs = pain_categories['PERFORMANCE']['messages']
    if len(perf_msgs) > 3:
        specific_problems.append({
            'title': 'AI Performance Optimizer',
            'problem_statement': f'Performance and speed issues ({len(perf_msgs)} messages)',
            'evidence_count': len(perf_msgs),
            'solution': 'Performance monitoring and optimization toolkit',
            'complexity': 'Medium',
            'market_potential': 'Medium',
            'sample_issues': perf_msgs[:3]
        })
    
    return specific_problems

def rank_business_opportunities(problems):
    """Rank problems by business opportunity potential"""
    
    for problem in problems:
        # Scoring system
        market_scores = {'Very High': 5, 'High': 4, 'Medium-High': 3.5, 'Medium': 3, 'Low': 2}
        complexity_scores = {'Low': 5, 'Medium': 3, 'High': 2, 'Very High': 1}
        
        market_score = market_scores.get(problem['market_potential'], 3)
        complexity_score = complexity_scores.get(problem['complexity'], 3)
        evidence_score = min(problem['evidence_count'] / 10, 5)  # Cap at 5
        
        # Weighted score
        problem['opportunity_score'] = (market_score * 2 + complexity_score + evidence_score) / 4
    
    return sorted(problems, key=lambda x: x['opportunity_score'], reverse=True)

def generate_final_report(user_messages, pain_categories, opportunities):
    """Generate comprehensive markdown report"""
    
    report = f"""# Discord Pain Point Analysis Report
*Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

## Executive Summary

Analyzed **{len(user_messages)} user messages** from the #claude-code channel in the Claude Developers Discord server to identify key pain points and business opportunities.

## Data Overview

- **Total User Messages**: {len(user_messages)}
- **Date Range**: Last 14 days
- **Unique Users**: {len(set(msg.get('author', {}).get('name', 'Unknown') for msg in user_messages))}

## Pain Point Distribution

| Category | Message Count | Percentage |
|----------|--------------|------------|
"""
    
    total_categorized = sum(len(cat['messages']) for cat in pain_categories.values())
    for category, data in sorted(pain_categories.items(), key=lambda x: len(x[1]['messages']), reverse=True):
        if len(data['messages']) > 0:
            percentage = (len(data['messages']) / total_categorized * 100) if total_categorized > 0 else 0
            report += f"| {category.replace('_', ' ').title()} | {len(data['messages'])} | {percentage:.1f}% |\n"
    
    report += f"""

## Top 3 Business Opportunities

Based on the analysis, here are the top 3 problems to solve, ranked by opportunity score:

"""
    
    for i, opp in enumerate(opportunities[:3], 1):
        report += f"""### {i}. {opp['title']}

**Problem**: {opp['problem_statement']}

**Evidence**: {opp['evidence_count']} user messages discussing this issue

**Proposed Solution**: {opp['solution']}

**Market Potential**: {opp['market_potential']}  
**Implementation Complexity**: {opp['complexity']}  
**Opportunity Score**: {opp['opportunity_score']:.2f}/5.0

**Sample User Complaints**:
"""
        for j, issue in enumerate(opp.get('sample_issues', [])[:2], 1):
            content_preview = issue['content'][:150] + '...' if len(issue['content']) > 150 else issue['content']
            report += f"""
{j}. *"{content_preview}"*  
   - User: {issue['author']}
"""
        
        report += "\n---\n\n"
    
    report += """## Implementation Recommendations

### Quick Wins (Start Here)
1. Focus on the highest scoring opportunity first
2. Build an MVP to validate the problem-solution fit
3. Get feedback from the Discord community

### Technical Approach
1. Use existing APIs and tools where possible
2. Start with a simple web interface
3. Add advanced features based on user feedback

### Monetization Strategy
- **Freemium Model**: Basic features free, advanced features paid
- **Usage-Based Pricing**: Pay per API call or processing time
- **Subscription Tiers**: Monthly plans for different user segments

## Next Steps

1. **Validate**: Reach out to users who reported these issues
2. **Prototype**: Build a minimal viable product
3. **Test**: Get beta users from the Discord community
4. **Iterate**: Improve based on feedback
5. **Launch**: Release to the broader market

## Appendix: Analysis Methodology

This analysis used:
- Pattern matching to identify pain points
- Frequency analysis to determine severity
- Weighted scoring for opportunity ranking
- Sample extraction for evidence

*End of Report*
"""
    
    return report

def main():
    print("=" * 50)
    print("ENHANCED DISCORD PAIN POINT ANALYSIS")
    print("=" * 50)
    
    # Load data
    print("\nLoading Discord export...")
    data = load_discord_data('data/claude_code_export.json')
    
    # Extract and analyze messages
    print("\nAnalyzing messages...")
    user_messages, pain_categories = extract_and_analyze_messages(data)
    
    # Identify specific problems
    print("\nIdentifying specific problems...")
    problems = identify_specific_problems(pain_categories)
    print(f"Found {len(problems)} potential business opportunities")
    
    # Rank opportunities
    print("\nRanking opportunities...")
    opportunities = rank_business_opportunities(problems)
    
    # Generate report
    print("\nGenerating final report...")
    report = generate_final_report(user_messages, pain_categories, opportunities)
    
    # Save report
    os.makedirs('results', exist_ok=True)
    with open('results/final_business_report.md', 'w', encoding='utf-8') as f:
        f.write(report)
    
    # Also save JSON data
    json_data = {
        'analysis_date': datetime.now().isoformat(),
        'statistics': {
            'total_user_messages': len(user_messages),
            'unique_users': len(set(msg.get('author', {}).get('name', 'Unknown') for msg in user_messages))
        },
        'pain_categories': {
            cat: len(data['messages']) for cat, data in pain_categories.items()
        },
        'opportunities': [
            {
                'rank': i+1,
                'title': opp['title'],
                'problem': opp['problem_statement'],
                'evidence_count': opp['evidence_count'],
                'score': opp['opportunity_score']
            }
            for i, opp in enumerate(opportunities[:3])
        ]
    }
    
    with open('results/analysis_data.json', 'w', encoding='utf-8') as f:
        json.dump(json_data, f, indent=2)
    
    print("\n" + "=" * 50)
    print("ANALYSIS COMPLETE!")
    print("=" * 50)
    print(f"\n✅ Report saved to: results/final_business_report.md")
    print(f"✅ Data saved to: results/analysis_data.json")
    
    print("\n🎯 TOP 3 OPPORTUNITIES:")
    for i, opp in enumerate(opportunities[:3], 1):
        print(f"\n{i}. {opp['title']}")
        print(f"   Score: {opp['opportunity_score']:.2f}/5.0")
        print(f"   Evidence: {opp['evidence_count']} messages")

if __name__ == "__main__":
    main()
