#!/usr/bin/env python3
"""
Decentro Voice KYC Verification Bot - CLEAN VERSION
A command-line voice bot for customer onboarding via KYC verification
No duplicate prompts
"""

import speech_recognition as sr
import json
import re
import os
from datetime import datetime
import sys
import tempfile


try:
    from gtts import gTTS
    USE_GTTS = True
except ImportError:
    USE_GTTS = False


class VoiceKYCBot:
    """Voice-based KYC verification bot for Decentro platform"""
    
    def __init__(self):
        """Initialize speech recognizer"""
        self.recognizer = sr.Recognizer()
        
        # KYC data storage
        self.kyc_data = {
            "name": "",
            "phone": "",
            "pan": "",
            "consent": False,
            "timestamp": "",
            "status": "incomplete"
        }
        
        # Maximum retry attempts for each field
        self.max_retries = 2
    
    def speak(self, text):
        """Convert text to speech"""
        print(f"\n🤖 Bot: {text}")
        
        if USE_GTTS:
            try:
                # Create temporary file for audio
                with tempfile.NamedTemporaryFile(delete=False, suffix='.mp3') as fp:
                    temp_file = fp.name
                
                # Generate speech (fast mode)
                tts = gTTS(text=text, lang='en', slow=False, tld='com')
                tts.save(temp_file)
                
                # Play audio FASTER using macOS 'afplay' with 1.5x speed
                os.system(f'afplay -r 1.5 {temp_file}')
                
                # Clean up
                os.remove(temp_file)
                
            except Exception as e:
                print(f"⚠️  Audio note: {e}")
        else:
            # Text-to-speech not available
            print("(Text-to-speech not available - please read prompts)")
    
    def listen(self):
        """Capture speech input and convert to text"""
        with sr.Microphone() as source:
            print("\n🎤 Listening... (Speak now)")
            
            # Adjust for ambient noise
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            
            try:
                audio = self.recognizer.listen(source, timeout=10, phrase_time_limit=15)
                text = self.recognizer.recognize_google(audio)
                print(f"👤 User: {text}")
                return text.strip()
            except sr.WaitTimeoutError:
                print("⚠️  No speech detected")
                return None
            except sr.UnknownValueError:
                print("⚠️  Could not understand audio")
                return None
            except sr.RequestError as e:
                print(f"⚠️  Speech recognition error: {e}")
                return None
    
    def validate_name(self, name):
        """Validate name input"""
        if not name or len(name.strip()) < 2:
            return False, "Name must be at least 2 characters long"
        
        # Extract name from common phrases
        name_lower = name.lower()
        prefixes = [
            "my name is ", "my full name is ", "i am ", "i'm ", 
            "this is ", "it's ", "its ", "the name is "
        ]
        
        cleaned_name = name
        for prefix in prefixes:
            if name_lower.startswith(prefix):
                cleaned_name = name[len(prefix):].strip()
                break
        
        # Check if name contains at least some letters
        if not re.search(r'[a-zA-Z]', cleaned_name):
            return False, "Name must contain letters"
        
        if len(cleaned_name.strip()) < 2:
            return False, "Name must be at least 2 characters long"
        
        return True, cleaned_name.strip()
    
    def validate_phone(self, phone):
        """Validate phone number (10 digits)"""
        phone_lower = phone.lower()
        prefixes = [
            "my phone number is ", "my number is ", "phone number is ",
            "it's ", "its ", "the number is ", "my mobile number is ",
            "mobile number is "
        ]
        
        cleaned_phone = phone
        for prefix in prefixes:
            if phone_lower.startswith(prefix):
                cleaned_phone = phone[len(prefix):].strip()
                break
        
        # Extract only digits
        digits = re.sub(r'\D', '', cleaned_phone)
        
        if len(digits) != 10:
            return False, "Phone number must be exactly 10 digits"
        
        return True, digits
    
    def validate_pan(self, pan):
        """Validate PAN format (10 alphanumeric characters)"""
        pan_lower = pan.lower()
        prefixes = [
            "my pan is ", "my pan number is ", "pan is ", "pan number is ",
            "it's ", "its ", "the pan is ", "my pan card number is "
        ]
        
        cleaned_pan = pan
        for prefix in prefixes:
            if pan_lower.startswith(prefix):
                cleaned_pan = pan[len(prefix):].strip()
                break
        
        # Remove spaces and convert to uppercase
        cleaned_pan = cleaned_pan.upper().replace(" ", "")
        
        # PAN format: AAAAA9999A
        pan_pattern = r'^[A-Z]{5}[0-9]{4}[A-Z]$'
        
        if not re.match(pan_pattern, cleaned_pan):
            return False, "PAN must be 10 characters: 5 letters, 4 digits, 1 letter"
        
        return True, cleaned_pan
    
    def validate_consent(self, response):
        """Validate consent response"""
        response_lower = response.lower()
        
        # Affirmative responses
        affirmative = [
            'yes','yas', 'yeah', 'yep', 'sure', 'okay', 'ok', 'agree', 'consent',
            'confirm', 'confirmed', 'correct', 'right', "that's correct",
            'thats correct', 'all correct', 'looks good', 'proceed'
        ]
        
        if any(word in response_lower for word in affirmative):
            return True, True
        
        # Negative responses
        negative = [
            'no', 'nope', 'nah', 'disagree', 'deny', 'cancel',
            'wrong', 'incorrect', 'not correct', 'stop'
        ]
        
        if any(word in response_lower for word in negative):
            return True, False
        
        return False, None
    
    def collect_field(self, field_name, prompt, validator, max_retries=2):
        """Generic method to collect and validate a field"""
        attempts = 0
        
        while attempts <= max_retries:
            self.speak(prompt)
            response = self.listen()
            
            if response is None:
                attempts += 1
                if attempts <= max_retries:
                    self.speak("I didn't catch that. Let me try again.")
                continue
            
            # Validate the response
            is_valid, result = validator(response)
            
            if is_valid:
                return result
            else:
                attempts += 1
                if attempts <= max_retries:
                    self.speak(f"{result}. Please try again.")
        
        return None
    
    def start_verification(self):
        """Main KYC verification flow"""
        print("\n" + "="*60)
        print("  DECENTRO KYC VERIFICATION SYSTEM")
        print("="*60)
        
        # Welcome message (only once)
        self.speak("Welcome to Decentro KYC verification. This process will take about 2 minutes. Let's begin.")
        
        # Step 1: Collect Name
        print("\n📝 Step 1/4: Name Collection")
        self.kyc_data["name"] = self.collect_field(
            "name",
            "May I have your full name?",
            self.validate_name
        )
        
        if not self.kyc_data["name"]:
            self.speak("I couldn't verify your name. Please try again later.")
            return False
        
        # Step 2: Collect Phone
        print("\n📝 Step 2/4: Phone Number Collection")
        phone_result = self.collect_field(
            "phone",
            "Thank you. What is your 10-digit mobile number?",
            self.validate_phone
        )
        
        if not phone_result:
            self.speak("I couldn't verify your phone number. Please try again later.")
            return False
        
        self.kyc_data["phone"] = phone_result
        
        # Step 3: Collect PAN
        print("\n📝 Step 3/4: PAN Collection")
        pan_result = self.collect_field(
            "pan",
            "Great. Now, please provide your 10-character PAN number.",
            self.validate_pan
        )
        
        if not pan_result:
            self.speak("I couldn't verify your PAN. Please try again later.")
            return False
        
        self.kyc_data["pan"] = pan_result
        
        # Step 4: Collect Consent
        print("\n📝 Step 4/4: Consent Verification")
        consent_result = self.collect_field(
            "consent",
            "Do you consent to Decentro verifying your KYC details? Please say yes or no.",
            self.validate_consent
        )
        
        if consent_result is None:
            self.speak("I couldn't verify your consent. Please try again later.")
            return False
        
        if not consent_result:
            self.speak("You have declined consent. KYC verification cannot proceed.")
            self.kyc_data["status"] = "declined"
            return False
        
        self.kyc_data["consent"] = True
        
        # Confirmation Summary
        print("\n✅ Verification Summary")
        summary = f"Confirming: Name {self.kyc_data['name']}, Phone {self.kyc_data['phone']}, PAN {self.kyc_data['pan']}. Is this correct? Say yes or no."
        
        self.speak(summary)
        
        # Get final confirmation (with multiple attempts)
        confirmation_attempts = 0
        while confirmation_attempts < 3:
            confirmation = self.listen()
            
            if confirmation is None:
                confirmation_attempts += 1
                if confirmation_attempts < 3:
                    self.speak("I didn't catch that. Please say yes or no.")
                continue
            
            is_valid, confirmed = self.validate_consent(confirmation)
            
            if is_valid:
                if confirmed:
                    self.kyc_data["status"] = "completed"
                    self.kyc_data["timestamp"] = datetime.now().isoformat()
                    self.speak("Thank you! Your KYC verification is complete.")
                    return True
                else:
                    self.speak("Verification cancelled.")
                    self.kyc_data["status"] = "cancelled"
                    return False
            else:
                confirmation_attempts += 1
                if confirmation_attempts < 3:
                    self.speak("Please say yes to confirm or no to cancel.")
        
        self.speak("Verification cancelled due to multiple failed attempts.")
        self.kyc_data["status"] = "cancelled"
        return False
    
    def save_session_log(self, filename="kyc_session.json"):
        """Save KYC session data to JSON file"""
        self.kyc_data["timestamp"] = datetime.now().isoformat()
        
        try:
            with open(filename, 'w') as f:
                json.dump(self.kyc_data, f, indent=2)
            print(f"\n💾 Session log saved to: {filename}")
            print("\n" + "="*60)
            print("SESSION DATA:")
            print("="*60)
            print(json.dumps(self.kyc_data, indent=2))
            return True
        except Exception as e:
            print(f"Error saving session log: {e}")
            return False


def main():
    """Main entry point"""
    print("\n" + "="*60)
    print("  Decentro Voice KYC Bot")
    print("="*60)
    print("\nℹ️  Make sure your microphone is connected and working.")
    print("ℹ️  Speak clearly when prompted.")
    print("ℹ️  You have 2 retry attempts for each question.")
    if USE_GTTS:
        print("ℹ️  Using Google TTS at 1.5x speed.\n")
    else:
        print("ℹ️  Text-to-speech not available - read prompts carefully.\n")
    
    input("Press Enter when ready to start...")
    
    try:
        bot = VoiceKYCBot()
        success = bot.start_verification()
        
        # Save session log
        bot.save_session_log()
        
        if success:
            print("\n✅ KYC Verification Completed Successfully!")
            sys.exit(0)
        else:
            print("\n⚠️  KYC Verification Incomplete")
            sys.exit(1)
    
    except KeyboardInterrupt:
        print("\n\n⚠️  Verification interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
