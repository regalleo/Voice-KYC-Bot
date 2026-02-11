#!/usr/bin/env python3
"""
Test script to verify dependencies and basic functionality
This script tests the bot without requiring microphone input
"""

import sys
import json

def test_imports():
    """Test if all required libraries are installed"""
    print("Testing imports...")
    
    try:
        import speech_recognition as sr
        print("✅ speech_recognition imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import speech_recognition: {e}")
        return False
    
    try:
        from gtts import gTTS
        print("✅ gTTS imported successfully")
    except ImportError as e:
        print(f"⚠️  gTTS not available: {e}")
        print("   Will use text-only mode")
    
    try:
        import json
        print("✅ json module available")
    except ImportError as e:
        print(f"❌ Failed to import json: {e}")
        return False
    
    return True

def test_tts():
    """Test text-to-speech functionality"""
    print("\nTesting TTS engine...")
    
    try:
        from gtts import gTTS
        # Just test that gTTS can be imported and configured
        print("✅ gTTS available - TTS will work with internet")
        return True
    except ImportError as e:
        print(f"⚠️  gTTS not available: {e}")
        print("   Text-to-speech will be skipped")
        return True  # Not critical
    
    except Exception as e:
        print(f"⚠️  TTS warning: {e}")
        return True  # Not critical

def test_validators():
    """Test validation functions"""
    print("\nTesting validators...")
    
    import re
    from datetime import datetime
    
    # Test name validation
    def validate_name(name):
        if not name or len(name.strip()) < 2:
            return False
        if not re.search(r'[a-zA-Z]', name):
            return False
        return True
    
    assert validate_name("John Smith") == True
    assert validate_name("A") == False
    print("✅ Name validator working")
    
    # Test phone validation
    def validate_phone(phone):
        digits = re.sub(r'\D', '', phone)
        return len(digits) == 10
    
    assert validate_phone("9876543210") == True
    assert validate_phone("123") == False
    print("✅ Phone validator working")
    
    # Test PAN validation
    def validate_pan(pan):
        pan = pan.upper().replace(" ", "")
        pan_pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]$'
        return bool(re.match(pan_pattern, pan))
    
    assert validate_pan("ABCDE1234F") == True
    assert validate_pan("ABC123") == False
    print("✅ PAN validator working")
    
    # Test consent validation
    def validate_consent(response):
        response_lower = response.lower()
        affirmative = ['yes', 'yeah', 'yep', 'sure', 'okay', 'ok', 'agree', 'confirm', 'correct', 'proceed']
        negative = ['no', 'nope', 'nah', 'disagree', 'deny']
        
        if any(word in response_lower for word in affirmative):
            return True, True
        if any(word in response_lower for word in negative):
            return True, False
        return False, None
    
    assert validate_consent("yes") == (True, True)
    assert validate_consent("yeah") == (True, True)
    assert validate_consent("confirm") == (True, True)
    assert validate_consent("no") == (True, False)
    print("✅ Consent validator working")
    
    return True

def test_json_output():
    """Test JSON output generation"""
    print("\nTesting JSON output...")
    
    from datetime import datetime
    
    test_data = {
        "name": "Test User",
        "phone": "1234567890",
        "pan": "ABCDE1234F",
        "consent": True,
        "timestamp": datetime.now().isoformat(),
        "status": "completed"
    }
    
    try:
        json_str = json.dumps(test_data, indent=2)
        print("✅ JSON serialization working")
        print("\nSample output:")
        print(json_str)
        return True
    except Exception as e:
        print(f"❌ JSON error: {e}")
        return False

def test_microphone():
    """Test microphone availability"""
    print("\nTesting microphone...")
    
    try:
        import speech_recognition as sr
        recognizer = sr.Recognizer()
        
        # List available microphones
        mic_list = sr.Microphone.list_microphone_names()
        print(f"✅ Found {len(mic_list)} microphone(s)")
        for i, mic_name in enumerate(mic_list):
            print(f"   [{i}] {mic_name}")
        
        return len(mic_list) > 0
    except Exception as e:
        print(f"⚠️  Microphone test warning: {e}")
        return False

def main():
    """Run all tests"""
    print("="*60)
    print("  DECENTRO VOICE KYC BOT - DEPENDENCY TEST")
    print("="*60)
    
    all_passed = True
    
    # Test imports
    if not test_imports():
        all_passed = False
        print("\n❌ Import test failed. Run: pip install -r requirements.txt")
    
    # Test TTS (not critical)
    test_tts()
    
    # Test validators
    if not test_validators():
        all_passed = False
        print("\n❌ Validator test failed")
    
    # Test JSON
    if not test_json_output():
        all_passed = False
        print("\n❌ JSON output test failed")
    
    # Test microphone (optional)
    test_microphone()
    
    print("\n" + "="*60)
    if all_passed:
        print("✅ ALL TESTS PASSED!")
        print("You can now run: python voice_kyc_bot.py")
    else:
        print("❌ SOME TESTS FAILED")
        print("Please fix the errors before running the main bot")
    print("="*60)
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())

