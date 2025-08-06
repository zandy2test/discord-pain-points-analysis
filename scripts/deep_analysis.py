import json
import re
from collections import defaultdict, Counter
from datetime import datetime
import os

def load_discord_data(filepath):
    """Load the exported Discord JSON data"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)

def create_detailed_pain_categories():
    """Create a comprehensive pain point categorization system with sub-categories"""
    
    return {
        'ERRORS_AND_DEBUGGING': {
            'display_name': 'Errors and Debugging',
            'subcategories': {
                'API_ERRORS': {
                    'patterns': [
                        r'api\s*error', r'api\s*fail', r'endpoint\s*error',
                        r'request\s*fail', r'response\s*error', r'status\s*code',
                        r'404|500|502|503', r'bad\s*request'
                    ],
                    'messages': [],
                    'severity_keywords': ['critical', 'blocking', 'urgent']
                },
                'AUTHENTICATION_ERRORS': {
                    'patterns': [
                        r'auth(entication)?\s*error', r'unauthorized', r'403|401',
                        r'permission\s*denied', r'access\s*denied', r'forbidden',
                        r'token\s*(expired|invalid)', r'credentials'
                    ],
                    'messages': [],
                    'severity_keywords': ['can\'t access', 'locked out']
                },
                'CONFIGURATION_ERRORS': {
                    'patterns': [
                        r'config(uration)?\s*error', r'setup\s*error', 
                        r'environment\s*variable', r'path\s*error',
                        r'missing\s*config', r'invalid\s*config'
                    ],
                    'messages': [],
                    'severity_keywords': ['won\'t start', 'broken']
                },
                'RUNTIME_ERRORS': {
                    'patterns': [
                        r'runtime\s*error', r'execution\s*error', r'crash',
                        r'exception', r'stack\s*trace', r'traceback',
                        r'undefined', r'null\s*pointer', r'type\s*error'
                    ],
                    'messages': [],
                    'severity_keywords': ['crashes', 'fatal']
                },
                'TIMEOUT_ERRORS': {
                    'patterns': [
                        r'timeout', r'timed?\s*out', r'too\s*long',
                        r'hangs?', r'freezes?', r'stuck', r'infinite\s*loop',
                        r'not\s*responding'
                    ],
                    'messages': [],
                    'severity_keywords': ['waiting forever', 'never completes']
                },
                'GENERAL_ERRORS': {
                    'patterns': [
                        r'error(?!.*api|.*auth|.*config|.*runtime|.*timeout)',
                        r'bug', r'issue', r'problem', r'fail',
                        r'doesn\'?t\s*work', r'not\s*working', r'broken'
                    ],
                    'messages': [],
                    'severity_keywords': ['help', 'urgent']
                }
            }
        },
        'INTEGRATION': {
            'display_name': 'Integration Issues',
            'subcategories': {
                'VSCODE_INTEGRATION': {
                    'patterns': [
                        r'vscode', r'vs\s*code', r'visual\s*studio\s*code',
                        r'extension\s*(error|issue|problem)', r'ide\s*integration',
                        r'editor', r'cursor'
                    ],
                    'messages': [],
                    'severity_keywords': ['can\'t use', 'not showing']
                },
                'CICD_INTEGRATION': {
                    'patterns': [
                        r'ci/cd', r'github\s*actions', r'jenkins', r'travis',
                        r'pipeline', r'deployment', r'continuous\s*integration',
                        r'build\s*fail', r'deploy'
                    ],
                    'messages': [],
                    'severity_keywords': ['deployment blocked', 'build broken']
                },
                'TOOL_INTEGRATION': {
                    'patterns': [
                        r'plugin', r'extension', r'addon', r'integration',
                        r'connect(ion|ing)?\s*(to|with)', r'third[\s-]?party',
                        r'external\s*tool', r'library'
                    ],
                    'messages': [],
                    'severity_keywords': ['incompatible', 'conflict']
                },
                'PLATFORM_SPECIFIC': {
                    'patterns': [
                        r'windows', r'mac(os)?', r'linux', r'ubuntu',
                        r'docker', r'kubernetes', r'container',
                        r'platform', r'operating\s*system'
                    ],
                    'messages': [],
                    'severity_keywords': ['doesn\'t support', 'only works on']
                },
                'API_INTEGRATION': {
                    'patterns': [
                        r'api\s*integration', r'webhook', r'endpoint',
                        r'rest(ful)?', r'graphql', r'soap',
                        r'api\s*call', r'request\s*response'
                    ],
                    'messages': [],
                    'severity_keywords': ['can\'t connect', 'integration broken']
                }
            }
        },
        'API_AND_AUTHENTICATION': {
            'display_name': 'API and Authentication',
            'subcategories': {
                'API_KEY_MANAGEMENT': {
                    'patterns': [
                        r'api\s*key', r'api\s*token', r'secret\s*key',
                        r'access\s*key', r'credentials', r'key\s*management',
                        r'rotate\s*key', r'expired\s*key'
                    ],
                    'messages': [],
                    'severity_keywords': ['lost key', 'key expired']
                },
                'RATE_LIMITING': {
                    'patterns': [
                        r'rate\s*limit', r'quota', r'throttl',
                        r'too\s*many\s*requests', r'429', r'limit\s*exceeded',
                        r'usage\s*limit', r'api\s*limit'
                    ],
                    'messages': [],
                    'severity_keywords': ['blocked', 'can\'t continue']
                },
                'BILLING_CREDITS': {
                    'patterns': [
                        r'billing', r'credit', r'payment', r'subscription',
                        r'cost', r'price', r'expensive', r'charge',
                        r'plan', r'tier', r'upgrade'
                    ],
                    'messages': [],
                    'severity_keywords': ['out of credits', 'too expensive']
                },
                'AUTHENTICATION_FLOW': {
                    'patterns': [
                        r'login', r'sign[\s-]?in', r'oauth', r'sso',
                        r'authenticate', r'authorization', r'auth\s*flow',
                        r'two[\s-]?factor', r'2fa'
                    ],
                    'messages': [],
                    'severity_keywords': ['can\'t login', 'locked out']
                }
            }
        },
        'CONTEXT_AND_MEMORY': {
            'display_name': 'Context and Memory',
            'subcategories': {
                'TOKEN_LIMITS': {
                    'patterns': [
                        r'token\s*limit', r'context\s*limit', r'too\s*(long|large)',
                        r'max(imum)?\s*tokens', r'truncat', r'cut\s*off',
                        r'context\s*window', r'100k|200k|128k'
                    ],
                    'messages': [],
                    'severity_keywords': ['loses context', 'forgets']
                },
                'MEMORY_MANAGEMENT': {
                    'patterns': [
                        r'memory', r'remember', r'forget', r'session',
                        r'conversation\s*history', r'previous\s*message',
                        r'context\s*retention', r'state'
                    ],
                    'messages': [],
                    'severity_keywords': ['amnesia', 'doesn\'t remember']
                },
                'CODEBASE_UNDERSTANDING': {
                    'patterns': [
                        r'understand(ing)?\s*code', r'codebase\s*context',
                        r'project\s*structure', r'file\s*context',
                        r'code\s*awareness', r'repository\s*context'
                    ],
                    'messages': [],
                    'severity_keywords': ['doesn\'t understand', 'wrong context']
                }
            }
        },
        'PERFORMANCE': {
            'display_name': 'Performance Issues',
            'subcategories': {
                'SPEED_ISSUES': {
                    'patterns': [
                        r'slow', r'fast(er)?', r'speed', r'quick',
                        r'performance', r'latency', r'delay',
                        r'response\s*time', r'lag'
                    ],
                    'messages': [],
                    'severity_keywords': ['unusably slow', 'takes forever']
                },
                'RESOURCE_USAGE': {
                    'patterns': [
                        r'cpu', r'memory\s*usage', r'ram', r'disk',
                        r'resource', r'consumption', r'efficient',
                        r'optimization', r'heavy'
                    ],
                    'messages': [],
                    'severity_keywords': ['crashes system', 'out of memory']
                },
                'SCALABILITY': {
                    'patterns': [
                        r'scale', r'concurrent', r'parallel', r'multiple',
                        r'batch', r'bulk', r'large\s*project',
                        r'enterprise', r'production'
                    ],
                    'messages': [],
                    'severity_keywords': ['doesn\'t scale', 'breaks at scale']
                }
            }
        },
        'FEATURES_AND_CAPABILITIES': {
            'display_name': 'Features and Capabilities',
            'subcategories': {
                'MISSING_FEATURES': {
                    'patterns': [
                        r'missing\s*feature', r'doesn\'?t\s*support',
                        r'can\'?t\s*do', r'unable\s*to', r'wish',
                        r'feature\s*request', r'should\s*be\s*able'
                    ],
                    'messages': [],
                    'severity_keywords': ['dealbreaker', 'need this']
                },
                'LANGUAGE_SUPPORT': {
                    'patterns': [
                        r'python', r'javascript', r'typescript', r'java',
                        r'c\+\+', r'rust', r'go(lang)?', r'ruby',
                        r'language\s*support', r'syntax'
                    ],
                    'messages': [],
                    'severity_keywords': ['doesn\'t support my language']
                },
                'FILE_HANDLING': {
                    'patterns': [
                        r'file\s*(type|format)', r'pdf', r'image', r'video',
                        r'csv', r'json', r'xml', r'binary',
                        r'upload', r'download', r'attachment'
                    ],
                    'messages': [],
                    'severity_keywords': ['can\'t read', 'unsupported format']
                },
                'AI_CAPABILITIES': {
                    'patterns': [
                        r'vision', r'voice', r'multi[\s-]?modal',
                        r'reasoning', r'logic', r'understand',
                        r'capability', r'intelligence', r'smart'
                    ],
                    'messages': [],
                    'severity_keywords': ['not smart enough', 'can\'t understand']
                }
            }
        },
        'INSTALLATION_AND_SETUP': {
            'display_name': 'Installation and Setup',
            'subcategories': {
                'DEPENDENCY_ISSUES': {
                    'patterns': [
                        r'dependency', r'package', r'npm', r'pip', r'yarn',
                        r'module', r'library', r'version\s*conflict',
                        r'requirement', r'missing\s*module'
                    ],
                    'messages': [],
                    'severity_keywords': ['won\'t install', 'broken dependencies']
                },
                'ENVIRONMENT_SETUP': {
                    'patterns': [
                        r'environment', r'env\s*var', r'path',
                        r'python\s*path', r'node\s*version',
                        r'virtual\s*env', r'conda', r'docker'
                    ],
                    'messages': [],
                    'severity_keywords': ['can\'t setup', 'environment broken']
                },
                'INITIAL_CONFIG': {
                    'patterns': [
                        r'initial\s*setup', r'first\s*time', r'getting\s*started',
                        r'configure', r'settings', r'preferences',
                        r'wizard', r'onboarding'
                    ],
                    'messages': [],
                    'severity_keywords': ['can\'t start', 'stuck at setup']
                }
            }
        },
        'DOCUMENTATION': {
            'display_name': 'Documentation',
            'subcategories': {
                'MISSING_DOCS': {
                    'patterns': [
                        r'no\s*doc', r'missing\s*doc', r'undocumented',
                        r'not\s*explained', r'no\s*example',
                        r'lacks?\s*documentation'
                    ],
                    'messages': [],
                    'severity_keywords': ['no documentation', 'completely undocumented']
                },
                'UNCLEAR_DOCS': {
                    'patterns': [
                        r'unclear', r'confus', r'vague', r'ambiguous',
                        r'doesn\'?t\s*explain', r'hard\s*to\s*understand',
                        r'documentation\s*(issue|problem)'
                    ],
                    'messages': [],
                    'severity_keywords': ['docs are wrong', 'misleading']
                },
                'TUTORIAL_REQUESTS': {
                    'patterns': [
                        r'tutorial', r'guide', r'how[\s-]?to',
                        r'example', r'sample', r'walkthrough',
                        r'step[\s-]?by[\s-]?step', r'learn'
                    ],
                    'messages': [],
                    'severity_keywords': ['need tutorial', 'no examples']
                }
            }
        }
    }

def analyze_user_patterns(user_messages):
    """Analyze user behavior patterns"""
    user_stats = defaultdict(lambda: {
        'message_count': 0,
        'categories_mentioned': set(),
        'skill_level': 'unknown',
        'urgency_count': 0,
        'solution_provider': False,
        'messages': []
    })
    
    skill_indicators = {
        'beginner': [r'new\s*to', r'beginner', r'first\s*time', r'just\s*started', r'noob', r'simple', r'basic'],
        'intermediate': [r'been\s*using', r'familiar', r'experience', r'worked\s*with'],
        'advanced': [r'production', r'enterprise', r'scale', r'optimize', r'performance', r'architecture', r'custom']
    }
    
    urgency_indicators = [r'urgent', r'asap', r'critical', r'blocking', r'emergency', r'immediately', r'now']
    solution_indicators = [r'solved', r'fixed', r'works\s*now', r'solution', r'figured\s*out', r'here\'?s\s*how']
    
    for msg in user_messages:
        author = msg.get('author', {}).get('name', 'Unknown')
        content = msg.get('content', '').lower()
        
        user_stats[author]['message_count'] += 1
        user_stats[author]['messages'].append(msg)
        
        # Check urgency
        for pattern in urgency_indicators:
            if re.search(pattern, content):
                user_stats[author]['urgency_count'] += 1
                break
        
        # Check if providing solutions
        for pattern in solution_indicators:
            if re.search(pattern, content):
                user_stats[author]['solution_provider'] = True
                break
        
        # Determine skill level
        for level, patterns in skill_indicators.items():
            for pattern in patterns:
                if re.search(pattern, content):
                    user_stats[author]['skill_level'] = level
                    break
    
    return dict(user_stats)

def analyze_messages_deep(data):
    """Deep analysis of messages with sub-categorization"""
    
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
    
    # Create detailed categories
    pain_categories = create_detailed_pain_categories()
    
    # Analyze each user message
    message_analysis = []
    
    for msg in user_messages:
        content = msg.get('content', '').lower()
        author = msg.get('author', {}).get('name', 'Unknown')
        timestamp = msg.get('timestamp', '')
        
        msg_data = {
            'id': msg.get('id', ''),
            'author': author,
            'content': msg.get('content', ''),
            'timestamp': timestamp,
            'categories': [],
            'subcategories': [],
            'severity': 'normal',
            'length': len(content)
        }
        
        # Check each category and subcategory
        for category_key, category_data in pain_categories.items():
            category_matched = False
            
            for subcat_key, subcat_data in category_data['subcategories'].items():
                for pattern in subcat_data['patterns']:
                    if re.search(pattern, content):
                        category_matched = True
                        msg_data['categories'].append(category_key)
                        msg_data['subcategories'].append(f"{category_key}.{subcat_key}")
                        
                        # Check severity
                        for severity_keyword in subcat_data.get('severity_keywords', []):
                            if re.search(severity_keyword, content):
                                msg_data['severity'] = 'high'
                                break
                        
                        subcat_data['messages'].append(msg_data)
                        break
                
                if category_matched:
                    break
        
        message_analysis.append(msg_data)
    
    # Analyze user patterns
    user_patterns = analyze_user_patterns(user_messages)
    
    # Generate statistics
    stats = generate_deep_statistics(pain_categories, message_analysis, user_patterns)
    
    return user_messages, pain_categories, message_analysis, user_patterns, stats

def generate_deep_statistics(pain_categories, message_analysis, user_patterns):
    """Generate comprehensive statistics from deep analysis"""
    
    stats = {
        'total_messages': len(message_analysis),
        'messages_with_issues': len([m for m in message_analysis if m['categories']]),
        'high_severity_count': len([m for m in message_analysis if m['severity'] == 'high']),
        'category_stats': {},
        'subcategory_stats': {},
        'top_users': [],
        'skill_distribution': Counter(),
        'urgency_stats': {
            'urgent_users': 0,
            'total_urgent_messages': 0
        },
        'solution_providers': []
    }
    
    # Category and subcategory statistics
    for category_key, category_data in pain_categories.items():
        total_cat_messages = 0
        subcats = {}
        
        for subcat_key, subcat_data in category_data['subcategories'].items():
            count = len(subcat_data['messages'])
            if count > 0:
                subcats[subcat_key] = {
                    'count': count,
                    'percentage': 0,  # Will calculate after
                    'high_severity': len([m for m in subcat_data['messages'] if m['severity'] == 'high'])
                }
                total_cat_messages += count
        
        # Calculate percentages
        for subcat_key in subcats:
            subcats[subcat_key]['percentage'] = (subcats[subcat_key]['count'] / total_cat_messages * 100) if total_cat_messages > 0 else 0
        
        if total_cat_messages > 0:
            stats['category_stats'][category_key] = {
                'display_name': category_data['display_name'],
                'total_messages': total_cat_messages,
                'subcategories': subcats
            }
    
    # User statistics
    for username, user_data in user_patterns.items():
        if user_data['skill_level'] != 'unknown':
            stats['skill_distribution'][user_data['skill_level']] += 1
        
        if user_data['urgency_count'] > 0:
            stats['urgency_stats']['urgent_users'] += 1
            stats['urgency_stats']['total_urgent_messages'] += user_data['urgency_count']
        
        if user_data['solution_provider']:
            stats['solution_providers'].append(username)
    
    # Top users by message count
    top_users = sorted(user_patterns.items(), key=lambda x: x[1]['message_count'], reverse=True)[:10]
    stats['top_users'] = [
        {
            'username': username,
            'message_count': data['message_count'],
            'skill_level': data['skill_level'],
            'is_solution_provider': data['solution_provider']
        }
        for username, data in top_users
    ]
    
    return stats

def identify_deep_opportunities(pain_categories, stats):
    """Identify specific business opportunities from deep analysis"""
    
    opportunities = []
    
    # Look for high-impact subcategories
    for category_key, category_stats in stats['category_stats'].items():
        for subcat_key, subcat_stats in category_stats['subcategories'].items():
            if subcat_stats['count'] > 100:  # Significant volume
                
                # Create opportunity based on subcategory
                opportunity_map = {
                    'API_ERRORS': {
                        'title': 'Intelligent API Error Handler',
                        'solution': 'AI-powered tool that automatically diagnoses and suggests fixes for API errors',
                        'complexity': 'High'
                    },
                    'TOKEN_LIMITS': {
                        'title': 'Context Optimization Engine',
                        'solution': 'Smart context compression and management system for LLMs',
                        'complexity': 'Very High'
                    },
                    'VSCODE_INTEGRATION': {
                        'title': 'Enhanced VSCode AI Assistant',
                        'solution': 'Improved VSCode extension with better error handling and features',
                        'complexity': 'Medium'
                    },
                    'API_KEY_MANAGEMENT': {
                        'title': 'Secure API Key Vault',
                        'solution': 'Centralized key management with rotation and monitoring',
                        'complexity': 'Medium'
                    },
                    'RATE_LIMITING': {
                        'title': 'Rate Limit Optimizer',
                        'solution': 'Intelligent request queuing and optimization system',
                        'complexity': 'Medium'
                    },
                    'DEPENDENCY_ISSUES': {
                        'title': 'Dependency Resolution Assistant',
                        'solution': 'Automated dependency conflict resolver and manager',
                        'complexity': 'High'
                    }
                }
                
                if subcat_key in opportunity_map:
                    opp = opportunity_map[subcat_key]
                    opp['evidence_count'] = subcat_stats['count']
                    opp['high_severity_count'] = subcat_stats['high_severity']
                    opp['category'] = category_key
                    opp['subcategory'] = subcat_key
                    
                    # Calculate opportunity score
                    severity_weight = (subcat_stats['high_severity'] / subcat_stats['count']) if subcat_stats['count'] > 0 else 0
                    volume_score = min(subcat_stats['count'] / 1000, 1) * 5
                    severity_score = severity_weight * 5
                    
                    opp['opportunity_score'] = (volume_score + severity_score) / 2
                    opportunities.append(opp)
    
    return sorted(opportunities, key=lambda x: x['opportunity_score'], reverse=True)

def save_deep_analysis_results(user_messages, pain_categories, stats, opportunities):
    """Save the deep analysis results"""
    
    # Create comprehensive JSON output
    deep_analysis = {
        'analysis_date': datetime.now().isoformat(),
        'overview': {
            'total_user_messages': len(user_messages),
            'messages_with_issues': stats['messages_with_issues'],
            'high_severity_messages': stats['high_severity_count'],
            'unique_users': len(stats['top_users'])
        },
        'category_breakdown': {},
        'user_insights': {
            'top_contributors': stats['top_users'][:5],
            'skill_distribution': dict(stats['skill_distribution']),
            'urgency_stats': stats['urgency_stats'],
            'solution_providers_count': len(stats['solution_providers'])
        },
        'opportunities': [],
        'detailed_subcategories': {}
    }
    
    # Add category breakdown with subcategories
    for cat_key, cat_stats in stats['category_stats'].items():
        deep_analysis['category_breakdown'][cat_key] = {
            'display_name': cat_stats['display_name'],
            'total_messages': cat_stats['total_messages'],
            'subcategories': []
        }
        
        for subcat_key, subcat_stats in cat_stats['subcategories'].items():
            deep_analysis['category_breakdown'][cat_key]['subcategories'].append({
                'name': subcat_key,
                'count': subcat_stats['count'],
                'percentage': round(subcat_stats['percentage'], 1),
                'high_severity': subcat_stats['high_severity']
            })
        
        # Sort subcategories by count
        deep_analysis['category_breakdown'][cat_key]['subcategories'].sort(
            key=lambda x: x['count'], reverse=True
        )
    
    # Add opportunities
    for i, opp in enumerate(opportunities[:10], 1):
        deep_analysis['opportunities'].append({
            'rank': i,
            'title': opp['title'],
            'category': opp['category'],
            'subcategory': opp['subcategory'],
            'evidence_count': opp['evidence_count'],
            'high_severity_count': opp['high_severity_count'],
            'solution': opp['solution'],
            'complexity': opp['complexity'],
            'score': round(opp['opportunity_score'], 2)
        })
    
    # Save to file
    os.makedirs('results', exist_ok=True)
    with open('results/deep_analysis_data.json', 'w', encoding='utf-8') as f:
        json.dump(deep_analysis, f, indent=2)
    
    return deep_analysis

def generate_enhanced_report(deep_analysis):
    """Generate an enhanced markdown report with deep insights"""
    
    report = f"""# Discord Channel Deep Analysis Report
*Generated: {deep_analysis['analysis_date']}*

## 📊 Executive Summary

Performed **deep analysis** of **{deep_analysis['overview']['total_user_messages']:,} user messages** with sub-categorization and severity scoring.

### Key Findings
- **{deep_analysis['overview']['messages_with_issues']:,}** messages contain identifiable issues
- **{deep_analysis['overview']['high_severity_messages']:,}** high-severity problems requiring urgent attention
- **{len(deep_analysis['opportunities'])}** concrete business opportunities identified

## 🎯 Problem Category Deep Dive

"""
    
    # Add detailed category breakdown
    for cat_key, cat_data in deep_analysis['category_breakdown'].items():
        report += f"""### {cat_data['display_name']} ({cat_data['total_messages']:,} messages)

| Subcategory | Messages | % of Category | High Severity |
|------------|----------|---------------|---------------|
"""
        for subcat in cat_data['subcategories']:
            report += f"| {subcat['name'].replace('_', ' ').title()} | {subcat['count']:,} | {subcat['percentage']:.1f}% | {subcat['high_severity']} |\n"
        
        report += "\n"
    
    # Add user insights
    report += f"""## 👥 User Insights

### Top Contributors
| User | Messages | Skill Level | Solution Provider |
|------|----------|-------------|-------------------|
"""
    for user in deep_analysis['user_insights']['top_contributors']:
        report += f"| {user['username']} | {user['message_count']} | {user['skill_level'].title()} | {'✅' if user['is_solution_provider'] else '❌'} |\n"
    
    # Add skill distribution
    skill_dist = deep_analysis['user_insights']['skill_distribution']
    if skill_dist:
        report += f"""
### Skill Level Distribution
- **Beginners**: {skill_dist.get('beginner', 0)} users
- **Intermediate**: {skill_dist.get('intermediate', 0)} users  
- **Advanced**: {skill_dist.get('advanced', 0)} users

### Urgency Metrics
- **Users reporting urgent issues**: {deep_analysis['user_insights']['urgency_stats']['urgent_users']}
- **Total urgent messages**: {deep_analysis['user_insights']['urgency_stats']['total_urgent_messages']}
"""
    
    # Add top opportunities
    report += """
## 💡 Top Business Opportunities

Based on deep analysis of problem patterns and severity:

"""
    
    for opp in deep_analysis['opportunities'][:5]:
        report += f"""### {opp['rank']}. {opp['title']}

**Category**: {opp['category'].replace('_', ' ').title()} > {opp['subcategory'].replace('_', ' ').title()}

**Evidence**: 
- Total Messages: {opp['evidence_count']:,}
- High Severity: {opp['high_severity_count']}
- Opportunity Score: **{opp['score']}/5.0**

**Solution**: {opp['solution']}

**Implementation Complexity**: {opp['complexity']}

---

"""
    
    report += """## 🚀 Implementation Strategy

### Phase 1: Quick Wins
Focus on subcategories with:
- High message volume (>500 messages)
- High severity ratio (>20% urgent)
- Clear solution paths

### Phase 2: Platform Building
- Create modular solutions that address multiple subcategories
- Build API-first architecture for extensibility
- Focus on integration capabilities

### Phase 3: Scale & Optimize
- Add AI/ML capabilities for predictive problem solving
- Enterprise features for team collaboration
- Performance optimization for large-scale deployments

## 📈 Market Validation Metrics

Key indicators supporting these opportunities:
1. **Problem Persistence**: Issues reported consistently over time
2. **User Frustration**: High severity and urgency indicators
3. **Community Size**: Large affected user base
4. **Solution Gaps**: Users seeking but not finding solutions

*End of Deep Analysis Report*
"""
    
    # Save report
    with open('results/deep_analysis_report.md', 'w', encoding='utf-8') as f:
        f.write(report)
    
    return report

def main():
    print("=" * 60)
    print("DEEP DISCORD PAIN POINT ANALYSIS")
    print("=" * 60)
    
    # Load data
    print("\nLoading Discord export...")
    data = load_discord_data('data/claude_code_export.json')
    
    # Perform deep analysis
    print("\nPerforming deep analysis with sub-categorization...")
    user_messages, pain_categories, message_analysis, user_patterns, stats = analyze_messages_deep(data)
    
    print(f"\n📊 Analysis Complete:")
    print(f"   - Analyzed {len(user_messages):,} user messages")
    print(f"   - Found {stats['messages_with_issues']:,} messages with issues")
    print(f"   - Identified {stats['high_severity_count']:,} high-severity problems")
    print(f"   - Discovered {len(stats['category_stats'])} main categories")
    
    # Print category summary
    print("\n📂 Category Breakdown:")
    for cat_key, cat_stats in stats['category_stats'].items():
        print(f"\n   {cat_stats['display_name']}:")
        print(f"   Total: {cat_stats['total_messages']:,} messages")
        
        # Show top 3 subcategories
        sorted_subcats = sorted(cat_stats['subcategories'].items(), 
                               key=lambda x: x[1]['count'], reverse=True)[:3]
        for subcat_key, subcat_stats in sorted_subcats:
            print(f"     - {subcat_key.replace('_', ' ').title()}: {subcat_stats['count']} ({subcat_stats['percentage']:.1f}%)")
    
    # Identify opportunities
    print("\nIdentifying business opportunities...")
    opportunities = identify_deep_opportunities(pain_categories, stats)
    
    # Save results
    print("\nSaving deep analysis results...")
    deep_analysis = save_deep_analysis_results(user_messages, pain_categories, stats, opportunities)
    
    # Generate report
    print("Generating enhanced report...")
    report = generate_enhanced_report(deep_analysis)
    
    print("\n" + "=" * 60)
    print("✅ DEEP ANALYSIS COMPLETE!")
    print("=" * 60)
    print(f"\n📁 Files Generated:")
    print(f"   - results/deep_analysis_data.json (detailed data)")
    print(f"   - results/deep_analysis_report.md (comprehensive report)")
    
    print(f"\n🎯 TOP 3 OPPORTUNITIES DISCOVERED:")
    for i, opp in enumerate(opportunities[:3], 1):
        print(f"\n   {i}. {opp['title']}")
        print(f"      Score: {opp['opportunity_score']:.2f}/5.0")
        print(f"      Evidence: {opp['evidence_count']:,} messages")
        print(f"      Category: {opp['category']} > {opp['subcategory']}")

if __name__ == "__main__":
    main()
