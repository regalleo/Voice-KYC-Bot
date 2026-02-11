# Decentro Voice KYC Verification Bot

A Python-based voice AI prototype for KYC (Know Your Customer) verification via voice interaction. This bot simulates a compliant KYC call for customer onboarding in fintech platforms, specifically designed for Decentro's payments infrastructure.

## 🎯 Features

- **Voice-based interaction**: Uses speech recognition to capture user responses
- **Text-to-Speech (TTS)**: Provides voice prompts and confirmations
- **KYC Data Collection**: Collects name, phone number, PAN, and consent
- **Input Validation**: 
  - Name: Minimum 2 characters, must contain letters
  - Phone: Exactly 10 digits
  - PAN: 10 alphanumeric characters (5 letters + 4 digits + 1 letter)
  - Consent: Yes/No validation
- **Error Handling**: Up to 2 retry attempts per field
- **Session Logging**: Outputs JSON file for backend integration
- **Compliant Flow**: Follows standard KYC verification process

## 🛠️ Technology Stack

- **Speech Recognition**: `speech_recognition` library with Google Speech API
- **Text-to-Speech**: `pyttsx3` (offline TTS engine)
- **Data Output**: JSON format for easy backend integration
- **Python Version**: 3.7+

## 📋 Prerequisites

- Python 3.7 or higher
- Microphone (built-in or external)
- Internet connection (for Google Speech Recognition API)
- Operating System: Windows, macOS, or Linux

### Platform-Specific Requirements

**macOS:**
```bash
brew install portaudio
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install python3-pyaudio portaudio19-dev espeak
```

**Windows:**
- PyAudio comes pre-built with pip on Windows
- Ensure microphone drivers are installed

## 🚀 Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd decentro-voice-kyc
```

### 2. Create Virtual Environment (Recommended)
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

**Note:** If PyAudio installation fails:

**macOS:**
```bash
pip install pyaudio
```

**Linux:**
```bash
sudo apt-get install portaudio19-dev python3-pyaudio
pip install pyaudio
```

**Windows:**
- Download PyAudio wheel from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio
- Install: `pip install PyAudio‑0.2.11‑cp3X‑cp3Xm‑win_amd64.whl`

## 🎮 Usage

### Run the Bot
```bash
python voice_kyc_bot.py
```

### Interaction Flow

1. **Welcome & Initialization**
   - Bot greets user and explains the process
   
2. **Name Collection**
   - Bot: "May I have your full name?"
   - User: Speaks their full name
   - Validation: Minimum 2 characters, must contain letters

3. **Phone Number Collection**
   - Bot: "What is your 10-digit mobile number?"
   - User: Speaks phone number
   - Validation: Exactly 10 digits

4. **PAN Collection**
   - Bot: "Please provide your 10-character PAN number"
   - User: Speaks PAN (can spell it out)
   - Validation: Format AAAAA9999A (5 letters, 4 digits, 1 letter)

5. **Consent Verification**
   - Bot: "Do you consent to Decentro verifying your KYC details?"
   - User: Says "yes" or "no"
   - Validation: Recognizes yes/no and variations

6. **Confirmation Summary**
   - Bot reads back all collected information
   - User confirms or cancels

7. **Session Log Creation**
   - Creates `kyc_session.json` with all collected data

### Sample Interaction

```
🤖 Bot: Welcome to Decentro KYC verification. This process will take about 2 minutes. Let's begin.

🤖 Bot: May I have your full name?
🎤 Listening... (Speak now)
👤 User: John Smith

🤖 Bot: Thank you. What is your 10-digit mobile number?
🎤 Listening... (Speak now)
👤 User: 9876543210

🤖 Bot: Great. Now, please provide your 10-character PAN number.
🎤 Listening... (Speak now)
👤 User: ABCDE1234F

🤖 Bot: Do you consent to Decentro verifying your KYC details?
🎤 Listening... (Speak now)
👤 User: Yes

🤖 Bot: Let me confirm your details...
```

## 📄 Output Format

The bot generates a `kyc_session.json` file:

```json
{
  "name": "John Smith",
  "phone": "9876543210",
  "pan": "ABCDE1234F",
  "consent": true,
  "timestamp": "2024-02-11T10:30:45.123456",
  "status": "completed"
}
```

### Status Values
- `completed`: Successful verification with consent
- `declined`: User declined consent
- `cancelled`: User cancelled during confirmation
- `incomplete`: Verification failed due to max retries

## 🎥 Demo Recording

A 1-minute demo video showing the bot in action is available:
- **Location**: `demo/kyc_bot_demo.mp4`
- **Format**: Screen recording with audio
- **Content**: Complete KYC flow from start to finish

## 🏗️ Architecture

```
voice_kyc_bot.py
├── VoiceKYCBot Class
│   ├── __init__(): Initialize SR and TTS
│   ├── speak(): Text-to-speech output
│   ├── listen(): Speech-to-text input
│   ├── validate_name(): Name validation
│   ├── validate_phone(): Phone validation
│   ├── validate_pan(): PAN validation
│   ├── validate_consent(): Consent validation
│   ├── collect_field(): Generic field collection with retries
│   ├── start_verification(): Main KYC flow
│   └── save_session_log(): JSON output
└── main(): Entry point
```

## 🔒 Security & Compliance

- **Mock PAN**: This prototype uses mock PAN validation for demonstration
- **Consent**: Explicit verbal consent is required and logged
- **Data Storage**: Session data stored locally in JSON format
- **Production Ready**: For production, integrate with Decentro Scanner APIs
- **No External APIs**: All processing is local except Google Speech Recognition

## 🛠️ Troubleshooting

### Microphone Not Working
```bash
# Test microphone
python -m speech_recognition
```

### TTS Not Working (Linux)
```bash
sudo apt-get install espeak
```

### PyAudio Installation Errors
- Ensure PortAudio is installed (see Prerequisites)
- On Windows, use pre-built wheels
- On macOS, install via Homebrew first

### Speech Recognition Errors
- Check internet connection (Google Speech API requires internet)
- Ensure microphone permissions are granted
- Speak clearly and at moderate pace
- Reduce background noise

## 📊 Validation Rules

| Field | Rule | Example |
|-------|------|---------|
| Name | Min 2 chars, contains letters | "John Smith" |
| Phone | Exactly 10 digits | "9876543210" |
| PAN | 5 letters + 4 digits + 1 letter | "ABCDE1234F" |
| Consent | Yes/No recognition | "yes", "yeah", "no", "nope" |

## 🚀 Future Enhancements

- [ ] Integration with Decentro Scanner APIs
- [ ] Multi-language support
- [ ] OTP verification via SMS
- [ ] Document upload integration
- [ ] Real-time PAN validation via API
- [ ] Aadhaar verification
- [ ] Video KYC support
- [ ] Dashboard for session management

## 📝 Development Notes

- **Development Time**: ~2-3 hours
- **Focus**: Working prototype over polish
- **Libraries**: All open-source and free
- **No External APIs**: Except Google Speech Recognition (free tier)

## 🤝 Integration with Decentro

This bot can be integrated with Decentro's APIs:

1. **Scanner APIs**: Send collected KYC data for verification
2. **Document Upload**: Extend to support document submission
3. **Video KYC**: Add video recording capabilities
4. **Webhook Integration**: Send session logs to backend

## 📞 Support

For issues or questions:
- Create an issue in the repository
- Check troubleshooting section
- Review sample output in `kyc_session.json`

## 📜 License

This is a prototype for assignment purposes.

---

**Built for Decentro AI SDE Assignment** | Python Voice KYC Prototype | 2024
