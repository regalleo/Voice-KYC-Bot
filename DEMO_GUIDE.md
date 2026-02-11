# Demo Recording Guide

## 🎥 Recording the 1-Minute Demo

### Pre-Recording Checklist

- [ ] Ensure microphone is working and tested
- [ ] Close unnecessary applications to reduce noise
- [ ] Test the bot once before recording
- [ ] Prepare your responses in advance
- [ ] Use screen recording software (QuickTime, OBS, etc.)

### Demo Script (60 seconds)

**Timing Breakdown:**
- 0:00-0:10 - Introduction and startup
- 0:10-0:20 - Name and phone collection
- 0:20-0:35 - PAN collection
- 0:35-0:45 - Consent verification
- 0:45-0:55 - Confirmation summary
- 0:55-1:00 - Success and JSON output

### Sample Responses to Use

Prepare these responses before recording:

1. **Name**: "Rajesh Kumar"
2. **Phone**: "Nine eight seven six five four three two one zero" or "9876543210"
3. **PAN**: "A B C D E one two three four F" or "ABCDE1234F"
4. **Consent**: "Yes"
5. **Confirmation**: "Yes"

### Recording Steps

#### Option 1: macOS (QuickTime)
```bash
1. Open QuickTime Player
2. File → New Screen Recording
3. Click record and select microphone
4. Run the bot: python voice_kyc_bot.py
5. Follow the script above
6. Stop recording (Cmd+Control+Esc)
7. Save as kyc_bot_demo.mp4
```

#### Option 2: Windows (Built-in)
```bash
1. Press Win+G to open Game Bar
2. Click the record button
3. Run the bot in command prompt
4. Follow the script above
5. Stop recording (Win+Alt+R)
6. Find video in Videos/Captures folder
```

#### Option 3: Linux (SimpleScreenRecorder)
```bash
1. Install: sudo apt-get install simplescreenrecorder
2. Open SimpleScreenRecorder
3. Configure audio input (microphone)
4. Start recording
5. Run the bot
6. Stop and save
```

#### Option 4: OBS Studio (All Platforms)
```bash
1. Download from: https://obsproject.com/
2. Add sources: Display Capture + Audio Input
3. Start recording
4. Run bot and follow script
5. Stop recording
6. File saved in Videos folder
```

### Phone Recording Alternative

If recording on computer is difficult, you can:

1. Run the bot on your computer
2. Use your phone to record the screen
3. Ensure audio is clear
4. Keep video under 1 minute
5. Transfer to computer

### What to Show in Demo

✅ **Must Include:**
- Terminal/command prompt with bot running
- Clear audio of both bot speaking and you responding
- All 4 steps: Name, Phone, PAN, Consent
- JSON output at the end
- Success message

⚠️ **Avoid:**
- Long pauses or silence
- Background noise
- Multiple retry attempts (use correct answers)
- Technical issues or errors

### Post-Recording

1. Review the video to ensure:
   - Audio is clear
   - All steps are visible
   - Duration is ~1 minute
   - JSON output is shown

2. Save as: `kyc_bot_demo.mp4` or `kyc_bot_demo.mov`

3. Upload to:
   - GitHub repository (if < 100MB)
   - Google Drive / Dropbox (share link in README)
   - YouTube (unlisted) and link in README

### Quick Test Recording Script

Before the final recording, do a quick test:

```bash
# Terminal commands to show in demo
cd decentro-voice-kyc
source venv/bin/activate  # or venv\Scripts\activate on Windows
python voice_kyc_bot.py
```

### Troubleshooting Demo Recording

**No Audio in Recording:**
- Check screen recorder settings
- Ensure microphone is selected as input
- Test with a simple recording first

**Video Too Large:**
- Use H.264 codec
- Reduce resolution to 1280x720
- Compress using HandBrake or similar

**Bot Not Responding:**
- Check microphone permissions
- Test microphone with test_setup.py first
- Ensure internet connection (for speech recognition)

---

## 📤 Submission Checklist

- [ ] Video is ~60 seconds long
- [ ] Audio is clear (bot and user)
- [ ] All KYC steps are shown
- [ ] JSON output is visible
- [ ] Video is uploaded and linked in README
- [ ] Repository is clean and organized
- [ ] README has setup instructions
- [ ] Sample JSON output included

---

**Good luck with your demo recording! 🎬**
