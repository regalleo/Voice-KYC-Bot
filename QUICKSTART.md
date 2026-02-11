# Quick Start Guide

Get the bot running in under 5 minutes!

## ⚡ Super Quick Start (Copy-Paste)

### macOS/Linux:
```bash
# Clone and setup
git clone <repo-url>
cd decentro-voice-kyc

# Auto setup (recommended)
./setup.sh

# Or manual setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Test installation
python test_setup.py

# Run the bot
python voice_kyc_bot.py
```

### Windows:
```cmd
# Clone and setup
git clone <repo-url>
cd decentro-voice-kyc

# Manual setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

# Test installation
python test_setup.py

# Run the bot
python voice_kyc_bot.py
```

## 🎤 Sample Conversation

**Bot**: "Welcome to Decentro KYC verification..."

**You**: *(Wait for prompt)*

**Bot**: "May I have your full name?"

**You**: "John Smith"

**Bot**: "Thank you. What is your 10-digit mobile number?"

**You**: "9876543210"

**Bot**: "Great. Now, please provide your 10-character PAN number."

**You**: "ABCDE1234F" *(or spell it out)*

**Bot**: "Do you consent to Decentro verifying your KYC details?"

**You**: "Yes"

**Bot**: "Let me confirm your details..." *(reads back all info)*

**You**: "Yes"

**Bot**: "Thank you! Your KYC verification is complete."

## 📋 Expected Output

After successful completion, you'll see:

```json
{
  "name": "John Smith",
  "phone": "9876543210",
  "pan": "ABCDE1234F",
  "consent": true,
  "timestamp": "2024-02-11T14:30:45.123456",
  "status": "completed"
}
```

## 🐛 Common Issues & Fixes

### "ModuleNotFoundError: No module named 'speech_recognition'"
```bash
pip install -r requirements.txt
```

### "PyAudio not found"
**macOS:**
```bash
brew install portaudio
pip install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

### "Microphone not working"
```bash
# Test microphone
python -m speech_recognition
```

### "No speech detected"
- Speak louder and clearer
- Check microphone permissions
- Reduce background noise
- Ensure microphone is not muted

## 💡 Pro Tips

1. **Speak Clearly**: Enunciate your words, especially for PAN
2. **Quiet Environment**: Reduce background noise for better recognition
3. **Wait for Prompt**: Let the bot finish speaking before you respond
4. **Spell PAN**: If recognition fails, spell out the PAN letter by letter
5. **Test First**: Run `test_setup.py` before the actual bot

## 📞 Test Responses

Keep these handy for testing:

| Field | Test Input | Alternative |
|-------|------------|-------------|
| Name | "John Smith" | "Priya Sharma" |
| Phone | "9876543210" | Say each digit separately |
| PAN | "ABCDE1234F" | "A B C D E 1 2 3 4 F" |
| Consent | "Yes" | "Yeah", "Sure", "Okay" |

## 🎯 Goals

- ✅ Complete KYC flow in under 2 minutes
- ✅ Zero errors with clear speech
- ✅ Generate valid JSON output
- ✅ Handle retries gracefully

## 📹 Recording Demo?

See [DEMO_GUIDE.md](DEMO_GUIDE.md) for detailed recording instructions.

---

**Need Help?** Check the main [README.md](README.md) for detailed documentation.

**Ready?** Run `python voice_kyc_bot.py` and start talking! 🎤
