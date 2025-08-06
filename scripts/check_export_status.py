import os
import json
from datetime import datetime

def check_export_status():
    """Check if the Discord export has completed"""
    export_file = 'data/claude_code_export.json'
    
    if os.path.exists(export_file):
        # Check file size and validity
        file_size = os.path.getsize(export_file)
        print(f"✅ Export file found: {export_file}")
        print(f"   File size: {file_size:,} bytes")
        
        try:
            with open(export_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                message_count = len(data.get('messages', []))
                print(f"   Messages exported: {message_count}")
                print(f"   Export appears valid!")
                return True
        except json.JSONDecodeError:
            print("   ⚠️ File exists but is not valid JSON (export may still be in progress)")
            return False
    else:
        print(f"⏳ Export file not found yet. Export still in progress...")
        return False

if __name__ == "__main__":
    print(f"Discord Export Status Check - {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 50)
    
    if check_export_status():
        print("\n🎉 Ready to run analysis!")
        print("   Run: python scripts/enhanced_analysis.py")
    else:
        print("\n⏳ Please wait for export to complete...")
